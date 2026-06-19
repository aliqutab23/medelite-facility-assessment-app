"""Core Python logic for the Medelite Facility Assessment Report Generator.

This file intentionally contains no JavaScript, no CSS file, and no custom HTML file.
It is the business engine used by the Streamlit app in app.py.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from io import BytesIO
import re
from typing import Any, Dict, Iterable, List, Optional, Tuple

import requests
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

NOT_AVAILABLE = "Not available"
API_ROOT = "https://data.cms.gov/provider-data/api/1/datastore/query"

DATASETS = {
    "provider_info": "4pq5-n9py",
    "claims_quality": "ijh5-nb2v",
    "state_averages": "xcdc-v8bm",
}

METRIC_DEFINITIONS = {
    "short_hospitalization": {
        "code": "521",
        "label": "Short Term Hospitalization",
        "type": "percent",
        "description_words": ["short", "stay", "rehospitalized"],
        "average_words": ["percentage", "short", "stay", "rehospitalized"],
    },
    "short_ed": {
        "code": "522",
        "label": "STR ED Visit",
        "type": "percent",
        "description_words": ["short", "stay", "outpatient", "emergency"],
        "average_words": ["percentage", "short", "stay", "outpatient", "emergency"],
    },
    "long_hospitalization": {
        "code": "551",
        "label": "LT Hospitalization",
        "type": "rate",
        "description_words": ["hospitalizations", "1000", "long", "stay"],
        "average_words": ["number", "hospitalizations", "1000", "long", "stay"],
    },
    "long_ed": {
        "code": "552",
        "label": "ED Visit",
        "type": "rate",
        "description_words": ["outpatient", "emergency", "1000", "long", "stay"],
        "average_words": ["number", "outpatient", "emergency", "1000", "long", "stay"],
    },
}

HOSPITALIZATION_ED_LABELS = [
    "Short Term Hospitalization",
    "STR National Avg. for Hospitalization",
    "STR State National Avg. for Hospitalization",
    "STR ED Visit",
    "STR ED Visits National Avg.",
    "STR ED Visits State Avg.",
    "LT Hospitalization",
    "LT National Avg. for Hospitalization",
    "LT State National Avg. for Hospitalization",
    "ED Visit",
    "LT ED Visits National Avg.",
    "LT ED Visits State Avg.",
]


@dataclass
class ManualInputs:
    """Values Medelite staff type manually because CMS does not store them."""

    facility_name_override: str = ""
    emr: str = ""
    current_census: str = ""
    patient_type: str = ""
    previous_coverage: str = "No"
    previous_provider_performance: str = ""
    medical_coverage: str = ""


@dataclass
class CmsPayload:
    """Values returned by CMS or by the fake demo data."""

    ccn: str
    provider: Dict[str, Any]
    claims_rows: List[Dict[str, Any]]
    state_average: Dict[str, Any]
    national_average: Dict[str, Any]
    warnings: List[str]


def normalize_key(value: Any) -> str:
    """Turn a messy column name into a simple comparable key."""
    return re.sub(r"_+", "_", re.sub(r"[^a-z0-9]+", "_", str(value or "").lower())).strip("_")


def normalize_text(value: Any) -> str:
    """Turn text into lower-case words so keyword matching is easier."""
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", str(value or "").lower())).strip()


def is_missing(value: Any) -> bool:
    """Return True when a value is empty, None, or only spaces."""
    return value is None or str(value).strip() == ""


def display_value(value: Any) -> str:
    """Return a friendly value for the report table."""
    return NOT_AVAILABLE if is_missing(value) else str(value).strip()


def get_any(row: Dict[str, Any], possible_names: Iterable[str]) -> Any:
    """Try several possible CMS column names and return the first value found."""
    if not row:
        return None
    normalized_row = {normalize_key(key): value for key, value in row.items()}
    for name in possible_names:
        if name in row:
            return row[name]
        normalized_name = normalize_key(name)
        if normalized_name in normalized_row:
            return normalized_row[normalized_name]
    return None


def find_column_by_words(row: Dict[str, Any], required_words: Iterable[str]) -> Any:
    """Find a column whose name contains every word in required_words."""
    required = [normalize_text(word) for word in required_words]
    for key, value in row.items():
        key_text = normalize_text(key)
        if all(word in key_text for word in required):
            return value
    return None


def clean_number(value: Any) -> Optional[float]:
    """Convert values like '18.7%' or '1,200' into a Python number."""
    if is_missing(value):
        return None
    cleaned = str(value).replace(",", "").replace("%", "").strip()
    try:
        return float(cleaned)
    except ValueError:
        return None


def trim_number(value: Any, digits: int = 2) -> str:
    """Format a number without unnecessary trailing zeros."""
    number = clean_number(value)
    if number is None:
        return display_value(value)
    return f"{number:.{digits}f}".rstrip("0").rstrip(".")


def format_metric_value(value: Any, metric_type: str) -> str:
    """Format percentages with a percent sign and rates as plain numbers."""
    if is_missing(value):
        return NOT_AVAILABLE
    number = clean_number(value)
    if number is None:
        return display_value(value)
    if metric_type == "percent":
        return f"{trim_number(number, 1)}%"
    return trim_number(number, 2)


def validate_ccn(raw_ccn: Any) -> str:
    """Clean and validate the CMS Certification Number entered by the user."""
    ccn = re.sub(r"[^a-zA-Z0-9]", "", str(raw_ccn or "")).upper()
    if not ccn:
        raise ValueError("Please enter a CMS Certification Number before lookup.")
    if len(ccn) != 6:
        raise ValueError("A CCN must be exactly 6 letters/numbers. Keep leading zeros if present.")
    return ccn


def build_query_url(dataset_id: str, conditions: List[Dict[str, str]], limit: int = 100) -> str:
    """Build the CMS Provider Data Catalog API URL."""
    from urllib.parse import urlencode

    params: Dict[str, str] = {"limit": str(limit)}
    for index, condition in enumerate(conditions):
        params[f"conditions[{index}][property]"] = condition["property"]
        params[f"conditions[{index}][value]"] = condition["value"]
        params[f"conditions[{index}][operator]"] = condition.get("operator", "=")
    return f"{API_ROOT}/{dataset_id}/0?{urlencode(params)}"


def parse_rows(json_payload: Any) -> List[Dict[str, Any]]:
    """Accept several common CMS response shapes and return a plain list of rows."""
    if isinstance(json_payload, list):
        return json_payload
    if isinstance(json_payload, dict):
        for key in ("results", "data", "records", "rows"):
            if isinstance(json_payload.get(key), list):
                return json_payload[key]
    return []


def query_cms_dataset(dataset_id: str, conditions: List[Dict[str, str]], label: str, limit: int = 100) -> List[Dict[str, Any]]:
    """Call one CMS dataset and return rows, or raise a clear error."""
    url = build_query_url(dataset_id, conditions, limit)
    response = requests.get(url, timeout=18)
    if not response.ok:
        raise RuntimeError(f"{label} failed with HTTP {response.status_code}.")
    return parse_rows(response.json())


def fetch_cms_payload(ccn: str) -> CmsPayload:
    """Fetch provider info, claims metrics, state averages, and national averages from CMS."""
    clean_ccn = validate_ccn(ccn)
    provider_rows = query_cms_dataset(
        DATASETS["provider_info"],
        [{"property": "cms_certification_number_ccn", "value": clean_ccn}],
        "Provider Information lookup",
        limit=5,
    )
    if not provider_rows:
        raise RuntimeError(f"No active nursing home was found in CMS for CCN {clean_ccn}.")

    provider = provider_rows[0]
    state = display_value(get_any(provider, ["state", "State"]))
    warnings: List[str] = []

    try:
        claims_rows = query_cms_dataset(
            DATASETS["claims_quality"],
            [{"property": "cms_certification_number_ccn", "value": clean_ccn}],
            "Claims Quality Measures lookup",
            limit=50,
        )
    except Exception as exc:
        claims_rows = []
        warnings.append(f"Claims quality data could not be loaded: {exc}")

    try:
        state_average_rows = query_cms_dataset(
            DATASETS["state_averages"],
            [{"property": "state_or_nation", "value": state}],
            f"State averages lookup for {state}",
            limit=5,
        )
    except Exception as exc:
        state_average_rows = []
        warnings.append(f"State averages could not be loaded: {exc}")

    try:
        national_average_rows = query_cms_dataset(
            DATASETS["state_averages"],
            [{"property": "state_or_nation", "value": "NATION"}],
            "National averages lookup",
            limit=5,
        )
    except Exception as exc:
        national_average_rows = []
        warnings.append(f"National averages could not be loaded: {exc}")

    if not claims_rows:
        warnings.append("No claims rows were returned; hospitalization/ED facility values may show as Not available.")
    if not state_average_rows:
        warnings.append("No state average row was returned; state benchmarks may show as Not available.")
    if not national_average_rows:
        warnings.append("No national average row was returned; national benchmarks may show as Not available.")

    return CmsPayload(
        ccn=clean_ccn,
        provider=provider,
        claims_rows=claims_rows,
        state_average=state_average_rows[0] if state_average_rows else {},
        national_average=national_average_rows[0] if national_average_rows else {},
        warnings=warnings,
    )


def find_claim_measure(claims_rows: List[Dict[str, Any]], metric_definition: Dict[str, Any]) -> Dict[str, Any]:
    """Find the CMS claims row for one hospitalization or ED metric."""
    for row in claims_rows:
        code = str(get_any(row, ["measure_code", "Measure Code"]) or "").strip()
        if code == metric_definition["code"]:
            return row
    for row in claims_rows:
        description = normalize_text(get_any(row, ["measure_description", "Measure Description", "description"]))
        if all(word in description for word in metric_definition["description_words"]):
            return row
    return {}


def extract_claim_score(row: Dict[str, Any], metric_type: str) -> str:
    """Extract the main score from a CMS claims row."""
    raw_score = get_any(
        row,
        [
            "adjusted_score",
            "Adjusted Score",
            "risk_adjusted_score",
            "risk-adjusted_score",
            "score",
            "Score",
            "observed_score",
            "Observed Score",
        ],
    )
    return format_metric_value(raw_score, metric_type)


def extract_average_score(row: Dict[str, Any], metric_definition: Dict[str, Any]) -> str:
    """Find the matching benchmark value in the State/US Averages row."""
    raw_average = find_column_by_words(row, metric_definition["average_words"])
    return format_metric_value(raw_average, metric_definition["type"])


def build_report(payload: CmsPayload, manual: ManualInputs) -> Dict[str, Any]:
    """Combine CMS data and Medelite manual inputs into one final report object."""
    provider = payload.provider
    state = display_value(get_any(provider, ["state", "State"]))
    address = display_value(get_any(provider, ["provider_address", "Provider Address", "address"]))
    city = display_value(get_any(provider, ["city_town", "City/Town", "city"]))
    location_from_cms = display_value(get_any(provider, ["location", "Location"]))
    location = f"{address}, {city}, {state}" if NOT_AVAILABLE not in (address, city, state) else location_from_cms
    legal_name = display_value(get_any(provider, ["provider_name", "Provider Name", "legal_business_name", "Legal Business Name"]))

    metrics: Dict[str, str] = {}
    for key, definition in METRIC_DEFINITIONS.items():
        claim_row = find_claim_measure(payload.claims_rows, definition)
        metrics[key] = extract_claim_score(claim_row, definition["type"])
        metrics[f"{key}_state"] = extract_average_score(payload.state_average, definition)
        metrics[f"{key}_national"] = extract_average_score(payload.national_average, definition)

    rows: List[Tuple[str, str]] = [
        ("Name of Facility", manual.facility_name_override or legal_name),
        ("Location", location),
        ("EMR", display_value(manual.emr)),
        ("Census Capacity", display_value(get_any(provider, ["number_of_certified_beds", "Number of Certified Beds"]))),
        ("Current Census", display_value(manual.current_census)),
        ("Type of Patient", display_value(manual.patient_type)),
        ("Previous Coverage from Medelite", display_value(manual.previous_coverage)),
        ("Previous Provider Performance from Medelite", display_value(manual.previous_provider_performance)),
        ("Medical Coverage", display_value(manual.medical_coverage)),
        ("Overall Star Rating", display_value(get_any(provider, ["overall_rating", "Overall Rating"]))),
        ("Health Inspection", display_value(get_any(provider, ["health_inspection_rating", "Health Inspection Rating"]))),
        ("Staffing", display_value(get_any(provider, ["staffing_rating", "Staffing Rating"]))),
        ("Quality of Resident Care", display_value(get_any(provider, ["qm_rating", "QM Rating", "quality_measure_rating"]))),
        ("Short Term Hospitalization", metrics["short_hospitalization"]),
        ("STR National Avg. for Hospitalization", metrics["short_hospitalization_national"]),
        ("STR State National Avg. for Hospitalization", metrics["short_hospitalization_state"]),
        ("STR ED Visit", metrics["short_ed"]),
        ("STR ED Visits National Avg.", metrics["short_ed_national"]),
        ("STR ED Visits State Avg.", metrics["short_ed_state"]),
        ("LT Hospitalization", metrics["long_hospitalization"]),
        ("LT National Avg. for Hospitalization", metrics["long_hospitalization_national"]),
        ("LT State National Avg. for Hospitalization", metrics["long_hospitalization_state"]),
        ("ED Visit", metrics["long_ed"]),
        ("LT ED Visits National Avg.", metrics["long_ed_national"]),
        ("LT ED Visits State Avg.", metrics["long_ed_state"]),
    ]

    benchmarks = [
        {"Metric": "Short-term hospitalization", "Facility": metrics["short_hospitalization"], "State": metrics["short_hospitalization_state"], "Nation": metrics["short_hospitalization_national"]},
        {"Metric": "Short-stay ED visits", "Facility": metrics["short_ed"], "State": metrics["short_ed_state"], "Nation": metrics["short_ed_national"]},
        {"Metric": "Long-term hospitalization", "Facility": metrics["long_hospitalization"], "State": metrics["long_hospitalization_state"], "Nation": metrics["long_hospitalization_national"]},
        {"Metric": "Long-stay ED visits", "Facility": metrics["long_ed"], "State": metrics["long_ed_state"], "Nation": metrics["long_ed_national"]},
    ]

    source_url = f"https://www.medicare.gov/care-compare/details/nursing-home/{payload.ccn}/view-all?state={state}"

    return {
        "ccn": payload.ccn,
        "state": state,
        "source_url": source_url,
        "generated_at": datetime.now().strftime("%Y-%m-%d %I:%M %p"),
        "warnings": payload.warnings,
        "rows": rows,
        "benchmarks": benchmarks,
    }


def fake_manual_inputs() -> ManualInputs:
    """Return fake Medelite-only values for demo mode."""
    return ManualInputs(
        facility_name_override="Sample Valley - Medelite Pilot",
        emr="PCC",
        current_census="154",
        patient_type="Long-term & Short-term",
        previous_coverage="Yes",
        previous_provider_performance="About 28 patients/day",
        medical_coverage="PCP, Optometry, Podiatry",
    )


def fake_cms_payload() -> CmsPayload:
    """Return fake CMS-style values so the app can be demonstrated without internet."""
    return CmsPayload(
        ccn="999999",
        provider={
            "cms_certification_number_ccn": "999999",
            "provider_name": "Sample Valley Skilled Nursing and Rehab Center",
            "provider_address": "100 Care Way",
            "city_town": "Example City",
            "state": "NY",
            "number_of_certified_beds": "180",
            "overall_rating": "3",
            "health_inspection_rating": "2",
            "staffing_rating": "4",
            "qm_rating": "5",
        },
        claims_rows=[
            {"measure_code": "521", "measure_description": "Percentage of short stay residents who were rehospitalized after a nursing home admission", "adjusted_score": "17.4"},
            {"measure_code": "522", "measure_description": "Percentage of short stay residents who had an outpatient emergency department visit", "adjusted_score": "10.8"},
            {"measure_code": "551", "measure_description": "Number of hospitalizations per 1000 long-stay resident days", "adjusted_score": "1.42"},
            {"measure_code": "552", "measure_description": "Number of outpatient emergency department visits per 1000 long-stay resident days", "adjusted_score": "4.90"},
        ],
        state_average={
            "state_or_nation": "NY",
            "Percentage of short stay residents who were rehospitalized after a nursing home admission": "20.2",
            "Percentage of short stay residents who had an outpatient emergency department visit": "12.6",
            "Number of hospitalizations per 1000 long-stay resident days": "1.70",
            "Number of outpatient emergency department visits per 1000 long-stay resident days": "5.80",
        },
        national_average={
            "state_or_nation": "NATION",
            "Percentage of short stay residents who were rehospitalized after a nursing home admission": "21.5",
            "Percentage of short stay residents who had an outpatient emergency department visit": "11.6",
            "Number of hospitalizations per 1000 long-stay resident days": "1.65",
            "Number of outpatient emergency department visits per 1000 long-stay resident days": "5.25",
        },
        warnings=[],
    )


def report_rows_as_markdown(report: Dict[str, Any]) -> str:
    """Create a plain-text markdown preview of the final report."""
    lines = ["# INFINITE - Managed by MEDELITE", "", "## FACILITY ASSESSMENT SNAPSHOT", f"State: {report['state']}", ""]
    lines.append("| Field | Value |")
    lines.append("|---|---|")
    for label, value in report["rows"]:
        lines.append(f"| {label} | {value} |")
    lines.append("")
    lines.append(f"Medicare source: {report['source_url']}")
    lines.append(f"Generated: {report['generated_at']}")
    return "\n".join(lines)


def _make_reportlab_table(rows: List[Tuple[str, str]]) -> Table:
    """Create the two-column PDF table."""
    table_data = [[Paragraph(f"<b>{label}</b>"), Paragraph(str(value))] for label, value in rows]
    table = Table(table_data, colWidths=[3.25 * inch, 3.25 * inch], repeatRows=0)
    style_commands = [
        ("GRID", (0, 0), (-1, -1), 0.55, colors.black),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 8.6),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]
    for index, (label, _) in enumerate(rows):
        if label in HOSPITALIZATION_ED_LABELS:
            style_commands.append(("BACKGROUND", (0, index), (0, index), colors.HexColor("#fff176")))
    table.setStyle(TableStyle(style_commands))
    return table


def create_pdf_bytes(report: Dict[str, Any]) -> bytes:
    """Generate a polished PDF report and return it as bytes."""
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, leftMargin=0.7 * inch, rightMargin=0.7 * inch, topMargin=0.55 * inch, bottomMargin=0.55 * inch)
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle("ReportTitle", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=15, alignment=1, spaceAfter=4)
    brand_style = ParagraphStyle("Brand", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=22, textColor=colors.HexColor("#ec1894"), alignment=1, spaceAfter=0)
    small_center = ParagraphStyle("SmallCenter", parent=styles["Normal"], alignment=1, fontSize=9, spaceAfter=8)
    link_style = ParagraphStyle("Link", parent=styles["Normal"], fontSize=8.5, textColor=colors.HexColor("#2563eb"), alignment=1)

    story = [
        Paragraph("INFINITE", brand_style),
        Paragraph("Managed by MEDELITE", small_center),
        Paragraph("FACILITY ASSESSMENT SNAPSHOT", title_style),
        Paragraph(report["state"], small_center),
        _make_reportlab_table(report["rows"]),
        Spacer(1, 0.14 * inch),
        Paragraph(f'<link href="{report["source_url"]}">Official Medicare Care Compare Source for CCN {report["ccn"]}</link>', link_style),
        Paragraph(f"Generated: {report['generated_at']}", small_center),
    ]
    doc.build(story)
    return buffer.getvalue()


def _add_hyperlink(paragraph, text: str, url: str) -> None:
    """Add a clickable hyperlink to a python-docx paragraph."""
    part = paragraph.part
    relationship_id = part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), relationship_id)
    run = OxmlElement("w:r")
    run_properties = OxmlElement("w:rPr")
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "2563EB")
    underline = OxmlElement("w:u")
    underline.set(qn("w:val"), "single")
    run_properties.append(color)
    run_properties.append(underline)
    run.append(run_properties)
    text_node = OxmlElement("w:t")
    text_node.text = text
    run.append(text_node)
    hyperlink.append(run)
    paragraph._p.append(hyperlink)


def create_docx_bytes(report: Dict[str, Any]) -> bytes:
    """Generate an editable Word document and return it as bytes."""
    document = Document()
    section = document.sections[0]
    section.top_margin = Inches(0.55)
    section.bottom_margin = Inches(0.55)
    section.left_margin = Inches(0.65)
    section.right_margin = Inches(0.65)

    brand = document.add_paragraph()
    brand.alignment = WD_ALIGN_PARAGRAPH.CENTER
    brand_run = brand.add_run("INFINITE")
    brand_run.bold = True
    brand_run.font.size = Pt(24)
    brand_run.font.color.rgb = RGBColor(236, 24, 148)

    managed = document.add_paragraph("Managed by MEDELITE")
    managed.alignment = WD_ALIGN_PARAGRAPH.CENTER

    title = document.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_run = title.add_run("FACILITY ASSESSMENT SNAPSHOT")
    title_run.bold = True
    title_run.font.size = Pt(14)

    state_para = document.add_paragraph(report["state"])
    state_para.alignment = WD_ALIGN_PARAGRAPH.CENTER

    table = document.add_table(rows=0, cols=2)
    table.style = "Table Grid"
    for label, value in report["rows"]:
        cells = table.add_row().cells
        label_run = cells[0].paragraphs[0].add_run(label)
        label_run.bold = True
        cells[1].text = str(value)
        if label in HOSPITALIZATION_ED_LABELS:
            shading = OxmlElement("w:shd")
            shading.set(qn("w:fill"), "FFF176")
            cells[0]._tc.get_or_add_tcPr().append(shading)

    document.add_paragraph()
    source = document.add_paragraph("Source: ")
    _add_hyperlink(source, f"Official Medicare Care Compare profile for CCN {report['ccn']}", report["source_url"])
    generated = document.add_paragraph(f"Generated: {report['generated_at']}")
    generated.alignment = WD_ALIGN_PARAGRAPH.CENTER

    buffer = BytesIO()
    document.save(buffer)
    return buffer.getvalue()


def safe_file_name(report: Dict[str, Any], extension: str) -> str:
    """Create a safe file name for download buttons."""
    facility_name = report["rows"][0][1]
    clean_name = re.sub(r"[^a-zA-Z0-9]+", "_", facility_name).strip("_")[:60]
    return f"{clean_name or 'facility'}_{report['ccn']}_assessment.{extension}"


def build_fake_report() -> Dict[str, Any]:
    """Build the final report using only fake demo values."""
    return build_report(fake_cms_payload(), fake_manual_inputs())
