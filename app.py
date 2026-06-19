"""Python-only Streamlit app for the Medelite Facility Assessment Report Generator."""

import pandas as pd
import streamlit as st

from report_core import (
    ManualInputs,
    build_fake_report,
    build_report,
    create_docx_bytes,
    create_pdf_bytes,
    fake_cms_payload,
    fake_manual_inputs,
    fetch_cms_payload,
    safe_file_name,
)

st.set_page_config(
    page_title="Medelite Facility Assessment Generator",
    page_icon="🏥",
    layout="wide",
)


def section_header(step_number: int, title: str, explanation: str) -> None:
    """Show a friendly numbered section header for non-technical users."""
    st.subheader(f"Step {step_number}: {title}")
    st.caption(explanation)


def show_metric_cards(report: dict) -> None:
    """Show the most important report values as simple cards."""
    rows = dict(report["rows"])
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Overall Star Rating", rows.get("Overall Star Rating", "Not available"))
    col2.metric("Quality of Resident Care", rows.get("Quality of Resident Care", "Not available"))
    col3.metric("Short Term Hospitalization", rows.get("Short Term Hospitalization", "Not available"))
    col4.metric("LT Hospitalization", rows.get("LT Hospitalization", "Not available"))


def show_benchmark_chart(report: dict) -> None:
    """Show facility/state/national comparisons as an easy bar chart."""
    chart_rows = []
    for item in report["benchmarks"]:
        for group in ["Facility", "State", "Nation"]:
            value = str(item[group]).replace("%", "")
            try:
                number = float(value)
            except ValueError:
                number = None
            chart_rows.append({"Metric": item["Metric"], "Benchmark": group, "Value": number})
    chart_df = pd.DataFrame(chart_rows).dropna()
    if chart_df.empty:
        st.info("No benchmark numbers are available to chart yet.")
        return
    st.bar_chart(chart_df, x="Metric", y="Value", color="Benchmark")


def show_report_table(report: dict) -> None:
    """Show the final two-column report table inside the app."""
    table_df = pd.DataFrame(report["rows"], columns=["Report Field", "Final Value"])
    st.dataframe(table_df, use_container_width=True, hide_index=True)


def get_manual_inputs(defaults: ManualInputs) -> ManualInputs:
    """Collect Medelite-only manual fields from simple form inputs."""
    name_override = st.text_input("Optional facility name override", value=defaults.facility_name_override)
    emr = st.text_input("EMR system", value=defaults.emr, help="Example: PCC, MatrixCare, PointClickCare")
    current_census = st.text_input("Current census", value=defaults.current_census, help="How many residents/patients are currently in the facility.")
    patient_type = st.text_input("Type of patient", value=defaults.patient_type, help="Example: Long-term & Short-term")
    previous_coverage = st.selectbox("Previous coverage from Medelite", ["Yes", "No"], index=0 if defaults.previous_coverage == "Yes" else 1)
    previous_performance = st.text_input("Previous provider performance from Medelite", value=defaults.previous_provider_performance)
    medical_coverage = st.text_input("Medical coverage", value=defaults.medical_coverage, help="Example: PCP, Optometry, Podiatry")
    return ManualInputs(
        facility_name_override=name_override,
        emr=emr,
        current_census=current_census,
        patient_type=patient_type,
        previous_coverage=previous_coverage,
        previous_provider_performance=previous_performance,
        medical_coverage=medical_coverage,
    )


def main() -> None:
    """Run the full Streamlit app."""
    st.title("INFINITE - Managed by MEDELITE")
    st.markdown("### Facility Assessment Snapshot Generator")
    st.write(
        "This Python app turns a facility CCN plus Medelite manual inputs into a clean assessment report. "
        "Use demo mode to understand the workflow without needing live CMS data."
    )

    with st.sidebar:
        st.header("How to use this app")
        st.write("1. Pick demo data or real CMS lookup.")
        st.write("2. Enter the facility CCN.")
        st.write("3. Fill in Medelite-only fields.")
        st.write("4. Click Generate Report.")
        st.write("5. Download PDF or Word output.")
        demo_mode = st.toggle("Use fake demo data", value=True)

    section_header(1, "Choose the data source", "Demo mode uses fake values so anyone can test the app safely.")
    if demo_mode:
        st.success("Demo mode is on. The app will use fake CMS-style data and fake Medelite inputs.")
        ccn = "999999"
        defaults = fake_manual_inputs()
    else:
        ccn = st.text_input("CMS Certification Number (CCN)", value="686123", max_chars=6)
        defaults = ManualInputs()

    section_header(2, "Enter Medelite manual inputs", "These values are internal operational details that do not come from CMS.")
    with st.form("manual_input_form"):
        manual_inputs = get_manual_inputs(defaults)
        generate = st.form_submit_button("Generate Report", type="primary")

    if generate:
        try:
            section_header(3, "Build the report", "The app combines CMS/fake data and Medelite manual fields into one final report object.")
            with st.spinner("Building report..."):
                if demo_mode:
                    report = build_fake_report()
                else:
                    cms_payload = fetch_cms_payload(ccn)
                    report = build_report(cms_payload, manual_inputs)
            st.session_state["report"] = report
            st.success("Report generated successfully.")
        except Exception as error:
            st.error(str(error))

    report = st.session_state.get("report")
    if not report:
        st.info("Click Generate Report to create the preview and download buttons.")
        return

    section_header(4, "Review the easy dashboard", "These cards and charts help non-technical users quickly understand the important numbers.")
    show_metric_cards(report)
    show_benchmark_chart(report)

    section_header(5, "Review the final table", "This table is the same information that goes into the PDF and Word document.")
    show_report_table(report)

    if report["warnings"]:
        st.warning("Some CMS data was missing or could not be loaded.")
        for warning in report["warnings"]:
            st.write(f"- {warning}")

    section_header(6, "Download the final report", "The same report object is used for both exports, so the numbers stay consistent.")
    pdf_bytes = create_pdf_bytes(report)
    docx_bytes = create_docx_bytes(report)
    col1, col2 = st.columns(2)
    with col1:
        st.download_button(
            "Download PDF",
            data=pdf_bytes,
            file_name=safe_file_name(report, "pdf"),
            mime="application/pdf",
        )
    with col2:
        st.download_button(
            "Download Word document",
            data=docx_bytes,
            file_name=safe_file_name(report, "docx"),
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        )

    st.markdown(f"Official Medicare source link: {report['source_url']}")


if __name__ == "__main__":
    main()
