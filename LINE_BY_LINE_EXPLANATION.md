# Line-by-Line Explanation

This document explains the Python-only app in simple language. It is intentionally written for someone who has little coding or healthcare background.

## app.py

### Line 1

```python
"""Python-only Streamlit app for the Medelite Facility Assessment Report Generator."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 2

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 3

```python
import pandas as pd
```

Imports a Python package so this file can use its tools.

### Line 4

```python
import streamlit as st
```

Imports a Python package so this file can use its tools.

### Line 5

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 6

```python
from report_core import (
```

Imports specific tools from another package or from our own Python file.

### Line 7

```python
    ManualInputs,
```

Runs one normal Python instruction as part of the app.

### Line 8

```python
    build_fake_report,
```

Runs one normal Python instruction as part of the app.

### Line 9

```python
    build_report,
```

Runs one normal Python instruction as part of the app.

### Line 10

```python
    create_docx_bytes,
```

Runs one normal Python instruction as part of the app.

### Line 11

```python
    create_pdf_bytes,
```

Runs one normal Python instruction as part of the app.

### Line 12

```python
    fake_cms_payload,
```

Runs one normal Python instruction as part of the app.

### Line 13

```python
    fake_manual_inputs,
```

Runs one normal Python instruction as part of the app.

### Line 14

```python
    fetch_cms_payload,
```

Runs one normal Python instruction as part of the app.

### Line 15

```python
    safe_file_name,
```

Runs one normal Python instruction as part of the app.

### Line 16

```python
)
```

Runs one normal Python instruction as part of the app.

### Line 17

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 18

```python
st.set_page_config(
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 19

```python
    page_title="Medelite Facility Assessment Generator",
```

Creates or updates a variable that the next lines will use.

### Line 20

```python
    page_icon="🏥",
```

Creates or updates a variable that the next lines will use.

### Line 21

```python
    layout="wide",
```

Creates or updates a variable that the next lines will use.

### Line 22

```python
)
```

Runs one normal Python instruction as part of the app.

### Line 23

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 24

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 25

```python
def section_header(step_number: int, title: str, explanation: str) -> None:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 26

```python
    """Show a friendly numbered section header for non-technical users."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 27

```python
    st.subheader(f"Step {step_number}: {title}")
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 28

```python
    st.caption(explanation)
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 29

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 30

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 31

```python
def show_metric_cards(report: dict) -> None:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 32

```python
    """Show the most important report values as simple cards."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 33

```python
    rows = dict(report["rows"])
```

Creates or updates a variable that the next lines will use.

### Line 34

```python
    col1, col2, col3, col4 = st.columns(4)
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 35

```python
    col1.metric("Overall Star Rating", rows.get("Overall Star Rating", "Not available"))
```

Runs one normal Python instruction as part of the app.

### Line 36

```python
    col2.metric("Quality of Resident Care", rows.get("Quality of Resident Care", "Not available"))
```

Runs one normal Python instruction as part of the app.

### Line 37

```python
    col3.metric("Short Term Hospitalization", rows.get("Short Term Hospitalization", "Not available"))
```

Runs one normal Python instruction as part of the app.

### Line 38

```python
    col4.metric("LT Hospitalization", rows.get("LT Hospitalization", "Not available"))
```

Runs one normal Python instruction as part of the app.

### Line 39

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 40

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 41

```python
def show_benchmark_chart(report: dict) -> None:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 42

```python
    """Show facility/state/national comparisons as an easy bar chart."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 43

```python
    chart_rows = []
```

Creates or updates a variable that the next lines will use.

### Line 44

```python
    for item in report["benchmarks"]:
```

Starts a loop so the app can repeat the same action for several items.

### Line 45

```python
        for group in ["Facility", "State", "Nation"]:
```

Starts a loop so the app can repeat the same action for several items.

### Line 46

```python
            value = str(item[group]).replace("%", "")
```

Creates or updates a variable that the next lines will use.

### Line 47

```python
            try:
```

Starts protected code where something might fail, such as an API request.

### Line 48

```python
                number = float(value)
```

Creates or updates a variable that the next lines will use.

### Line 49

```python
            except ValueError:
```

Handles an error gracefully instead of letting the app crash.

### Line 50

```python
                number = None
```

Creates or updates a variable that the next lines will use.

### Line 51

```python
            chart_rows.append({"Metric": item["Metric"], "Benchmark": group, "Value": number})
```

Runs one normal Python instruction as part of the app.

### Line 52

```python
    chart_df = pd.DataFrame(chart_rows).dropna()
```

Creates or updates a variable that the next lines will use.

### Line 53

```python
    if chart_df.empty:
```

Checks a condition so the app can choose the right path.

### Line 54

```python
        st.info("No benchmark numbers are available to chart yet.")
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 55

```python
        return
```

Runs one normal Python instruction as part of the app.

### Line 56

```python
    st.bar_chart(chart_df, x="Metric", y="Value", color="Benchmark")
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 57

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 58

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 59

```python
def show_report_table(report: dict) -> None:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 60

```python
    """Show the final two-column report table inside the app."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 61

```python
    table_df = pd.DataFrame(report["rows"], columns=["Report Field", "Final Value"])
```

Creates or updates a variable that the next lines will use.

### Line 62

```python
    st.dataframe(table_df, use_container_width=True, hide_index=True)
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 63

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 64

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 65

```python
def get_manual_inputs(defaults: ManualInputs) -> ManualInputs:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 66

```python
    """Collect Medelite-only manual fields from simple form inputs."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 67

```python
    name_override = st.text_input("Optional facility name override", value=defaults.facility_name_override)
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 68

```python
    emr = st.text_input("EMR system", value=defaults.emr, help="Example: PCC, MatrixCare, PointClickCare")
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 69

```python
    current_census = st.text_input("Current census", value=defaults.current_census, help="How many residents/patients are currently in the facility.")
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 70

```python
    patient_type = st.text_input("Type of patient", value=defaults.patient_type, help="Example: Long-term & Short-term")
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 71

```python
    previous_coverage = st.selectbox("Previous coverage from Medelite", ["Yes", "No"], index=0 if defaults.previous_coverage == "Yes" else 1)
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 72

```python
    previous_performance = st.text_input("Previous provider performance from Medelite", value=defaults.previous_provider_performance)
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 73

```python
    medical_coverage = st.text_input("Medical coverage", value=defaults.medical_coverage, help="Example: PCP, Optometry, Podiatry")
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 74

```python
    return ManualInputs(
```

Sends the final answer from this function back to the rest of the app.

### Line 75

```python
        facility_name_override=name_override,
```

Creates or updates a variable that the next lines will use.

### Line 76

```python
        emr=emr,
```

Creates or updates a variable that the next lines will use.

### Line 77

```python
        current_census=current_census,
```

Creates or updates a variable that the next lines will use.

### Line 78

```python
        patient_type=patient_type,
```

Creates or updates a variable that the next lines will use.

### Line 79

```python
        previous_coverage=previous_coverage,
```

Creates or updates a variable that the next lines will use.

### Line 80

```python
        previous_provider_performance=previous_performance,
```

Creates or updates a variable that the next lines will use.

### Line 81

```python
        medical_coverage=medical_coverage,
```

Creates or updates a variable that the next lines will use.

### Line 82

```python
    )
```

Runs one normal Python instruction as part of the app.

### Line 83

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 84

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 85

```python
def main() -> None:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 86

```python
    """Run the full Streamlit app."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 87

```python
    st.title("INFINITE - Managed by MEDELITE")
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 88

```python
    st.markdown("### Facility Assessment Snapshot Generator")
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 89

```python
    st.write(
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 90

```python
        "This Python app turns a facility CCN plus Medelite manual inputs into a clean assessment report. "
```

Runs one normal Python instruction as part of the app.

### Line 91

```python
        "Use demo mode to understand the workflow without needing live CMS data."
```

Runs one normal Python instruction as part of the app.

### Line 92

```python
    )
```

Runs one normal Python instruction as part of the app.

### Line 93

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 94

```python
    with st.sidebar:
```

Starts a managed block, usually for a form, layout section, or safe file-like operation.

### Line 95

```python
        st.header("How to use this app")
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 96

```python
        st.write("1. Pick demo data or real CMS lookup.")
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 97

```python
        st.write("2. Enter the facility CCN.")
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 98

```python
        st.write("3. Fill in Medelite-only fields.")
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 99

```python
        st.write("4. Click Generate Report.")
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 100

```python
        st.write("5. Download PDF or Word output.")
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 101

```python
        demo_mode = st.toggle("Use fake demo data", value=True)
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 102

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 103

```python
    section_header(1, "Choose the data source", "Demo mode uses fake values so anyone can test the app safely.")
```

Runs one normal Python instruction as part of the app.

### Line 104

```python
    if demo_mode:
```

Checks a condition so the app can choose the right path.

### Line 105

```python
        st.success("Demo mode is on. The app will use fake CMS-style data and fake Medelite inputs.")
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 106

```python
        ccn = "999999"
```

Creates or updates a variable that the next lines will use.

### Line 107

```python
        defaults = fake_manual_inputs()
```

Creates or updates a variable that the next lines will use.

### Line 108

```python
    else:
```

Handles the fallback path when the earlier condition was not true.

### Line 109

```python
        ccn = st.text_input("CMS Certification Number (CCN)", value="686123", max_chars=6)
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 110

```python
        defaults = ManualInputs()
```

Creates or updates a variable that the next lines will use.

### Line 111

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 112

```python
    section_header(2, "Enter Medelite manual inputs", "These values are internal operational details that do not come from CMS.")
```

Runs one normal Python instruction as part of the app.

### Line 113

```python
    with st.form("manual_input_form"):
```

Starts a managed block, usually for a form, layout section, or safe file-like operation.

### Line 114

```python
        manual_inputs = get_manual_inputs(defaults)
```

Creates or updates a variable that the next lines will use.

### Line 115

```python
        generate = st.form_submit_button("Generate Report", type="primary")
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 116

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 117

```python
    if generate:
```

Checks a condition so the app can choose the right path.

### Line 118

```python
        try:
```

Starts protected code where something might fail, such as an API request.

### Line 119

```python
            section_header(3, "Build the report", "The app combines CMS/fake data and Medelite manual fields into one final report object.")
```

Runs one normal Python instruction as part of the app.

### Line 120

```python
            with st.spinner("Building report..."):
```

Starts a managed block, usually for a form, layout section, or safe file-like operation.

### Line 121

```python
                if demo_mode:
```

Checks a condition so the app can choose the right path.

### Line 122

```python
                    report = build_fake_report()
```

Creates or updates a variable that the next lines will use.

### Line 123

```python
                else:
```

Handles the fallback path when the earlier condition was not true.

### Line 124

```python
                    cms_payload = fetch_cms_payload(ccn)
```

Creates or updates a variable that the next lines will use.

### Line 125

```python
                    report = build_report(cms_payload, manual_inputs)
```

Creates or updates a variable that the next lines will use.

### Line 126

```python
            st.session_state["report"] = report
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 127

```python
            st.success("Report generated successfully.")
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 128

```python
        except Exception as error:
```

Handles an error gracefully instead of letting the app crash.

### Line 129

```python
            st.error(str(error))
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 130

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 131

```python
    report = st.session_state.get("report")
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 132

```python
    if not report:
```

Checks a condition so the app can choose the right path.

### Line 133

```python
        st.info("Click Generate Report to create the preview and download buttons.")
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 134

```python
        return
```

Runs one normal Python instruction as part of the app.

### Line 135

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 136

```python
    section_header(4, "Review the easy dashboard", "These cards and charts help non-technical users quickly understand the important numbers.")
```

Runs one normal Python instruction as part of the app.

### Line 137

```python
    show_metric_cards(report)
```

Runs one normal Python instruction as part of the app.

### Line 138

```python
    show_benchmark_chart(report)
```

Runs one normal Python instruction as part of the app.

### Line 139

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 140

```python
    section_header(5, "Review the final table", "This table is the same information that goes into the PDF and Word document.")
```

Runs one normal Python instruction as part of the app.

### Line 141

```python
    show_report_table(report)
```

Runs one normal Python instruction as part of the app.

### Line 142

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 143

```python
    if report["warnings"]:
```

Checks a condition so the app can choose the right path.

### Line 144

```python
        st.warning("Some CMS data was missing or could not be loaded.")
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 145

```python
        for warning in report["warnings"]:
```

Starts a loop so the app can repeat the same action for several items.

### Line 146

```python
            st.write(f"- {warning}")
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 147

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 148

```python
    section_header(6, "Download the final report", "The same report object is used for both exports, so the numbers stay consistent.")
```

Runs one normal Python instruction as part of the app.

### Line 149

```python
    pdf_bytes = create_pdf_bytes(report)
```

Creates or updates a variable that the next lines will use.

### Line 150

```python
    docx_bytes = create_docx_bytes(report)
```

Creates or updates a variable that the next lines will use.

### Line 151

```python
    col1, col2 = st.columns(2)
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 152

```python
    with col1:
```

Starts a managed block, usually for a form, layout section, or safe file-like operation.

### Line 153

```python
        st.download_button(
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 154

```python
            "Download PDF",
```

Runs one normal Python instruction as part of the app.

### Line 155

```python
            data=pdf_bytes,
```

Creates or updates a variable that the next lines will use.

### Line 156

```python
            file_name=safe_file_name(report, "pdf"),
```

Creates or updates a variable that the next lines will use.

### Line 157

```python
            mime="application/pdf",
```

Creates or updates a variable that the next lines will use.

### Line 158

```python
        )
```

Runs one normal Python instruction as part of the app.

### Line 159

```python
    with col2:
```

Starts a managed block, usually for a form, layout section, or safe file-like operation.

### Line 160

```python
        st.download_button(
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 161

```python
            "Download Word document",
```

Runs one normal Python instruction as part of the app.

### Line 162

```python
            data=docx_bytes,
```

Creates or updates a variable that the next lines will use.

### Line 163

```python
            file_name=safe_file_name(report, "docx"),
```

Creates or updates a variable that the next lines will use.

### Line 164

```python
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
```

Creates or updates a variable that the next lines will use.

### Line 165

```python
        )
```

Runs one normal Python instruction as part of the app.

### Line 166

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 167

```python
    st.markdown(f"Official Medicare source link: {report['source_url']}")
```

Shows something in the Streamlit web app, such as text, a form input, a table, or a download button.

### Line 168

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 169

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 170

```python
if __name__ == "__main__":
```

Runs the app only when this file is started directly.

### Line 171

```python
    main()
```

Runs one normal Python instruction as part of the app.

## report_core.py

### Line 1

```python
"""Core Python logic for the Medelite Facility Assessment Report Generator.
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 2

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 3

```python
This file intentionally contains no JavaScript, no CSS file, and no custom HTML file.
```

Runs one normal Python instruction as part of the app.

### Line 4

```python
It is the business engine used by the Streamlit app in app.py.
```

Runs one normal Python instruction as part of the app.

### Line 5

```python
"""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 6

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 7

```python
from __future__ import annotations
```

Keeps type-hint behavior modern and consistent across Python versions.

### Line 8

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 9

```python
from dataclasses import dataclass
```

Imports specific tools from another package or from our own Python file.

### Line 10

```python
from datetime import datetime
```

Imports specific tools from another package or from our own Python file.

### Line 11

```python
from io import BytesIO
```

Imports specific tools from another package or from our own Python file.

### Line 12

```python
import re
```

Imports a Python package so this file can use its tools.

### Line 13

```python
from typing import Any, Dict, Iterable, List, Optional, Tuple
```

Imports specific tools from another package or from our own Python file.

### Line 14

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 15

```python
import requests
```

Imports a Python package so this file can use its tools.

### Line 16

```python
from docx import Document
```

Imports specific tools from another package or from our own Python file.

### Line 17

```python
from docx.enum.text import WD_ALIGN_PARAGRAPH
```

Imports specific tools from another package or from our own Python file.

### Line 18

```python
from docx.oxml import OxmlElement
```

Imports specific tools from another package or from our own Python file.

### Line 19

```python
from docx.oxml.ns import qn
```

Imports specific tools from another package or from our own Python file.

### Line 20

```python
from docx.shared import Inches, Pt, RGBColor
```

Imports specific tools from another package or from our own Python file.

### Line 21

```python
from reportlab.lib import colors
```

Imports specific tools from another package or from our own Python file.

### Line 22

```python
from reportlab.lib.pagesizes import letter
```

Imports specific tools from another package or from our own Python file.

### Line 23

```python
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
```

Imports specific tools from another package or from our own Python file.

### Line 24

```python
from reportlab.lib.units import inch
```

Imports specific tools from another package or from our own Python file.

### Line 25

```python
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle
```

Imports specific tools from another package or from our own Python file.

### Line 26

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 27

```python
NOT_AVAILABLE = "Not available"
```

Creates or updates a variable that the next lines will use.

### Line 28

```python
API_ROOT = "https://data.cms.gov/provider-data/api/1/datastore/query"
```

Creates or updates a variable that the next lines will use.

### Line 29

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 30

```python
DATASETS = {
```

Defines a constant, which is a fixed value the app reuses in many places.

### Line 31

```python
    "provider_info": "4pq5-n9py",
```

Runs one normal Python instruction as part of the app.

### Line 32

```python
    "claims_quality": "ijh5-nb2v",
```

Runs one normal Python instruction as part of the app.

### Line 33

```python
    "state_averages": "xcdc-v8bm",
```

Runs one normal Python instruction as part of the app.

### Line 34

```python
}
```

Runs one normal Python instruction as part of the app.

### Line 35

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 36

```python
METRIC_DEFINITIONS = {
```

Defines a constant, which is a fixed value the app reuses in many places.

### Line 37

```python
    "short_hospitalization": {
```

Runs one normal Python instruction as part of the app.

### Line 38

```python
        "code": "521",
```

Runs one normal Python instruction as part of the app.

### Line 39

```python
        "label": "Short Term Hospitalization",
```

Runs one normal Python instruction as part of the app.

### Line 40

```python
        "type": "percent",
```

Runs one normal Python instruction as part of the app.

### Line 41

```python
        "description_words": ["short", "stay", "rehospitalized"],
```

Runs one normal Python instruction as part of the app.

### Line 42

```python
        "average_words": ["percentage", "short", "stay", "rehospitalized"],
```

Runs one normal Python instruction as part of the app.

### Line 43

```python
    },
```

Runs one normal Python instruction as part of the app.

### Line 44

```python
    "short_ed": {
```

Runs one normal Python instruction as part of the app.

### Line 45

```python
        "code": "522",
```

Runs one normal Python instruction as part of the app.

### Line 46

```python
        "label": "STR ED Visit",
```

Runs one normal Python instruction as part of the app.

### Line 47

```python
        "type": "percent",
```

Runs one normal Python instruction as part of the app.

### Line 48

```python
        "description_words": ["short", "stay", "outpatient", "emergency"],
```

Runs one normal Python instruction as part of the app.

### Line 49

```python
        "average_words": ["percentage", "short", "stay", "outpatient", "emergency"],
```

Runs one normal Python instruction as part of the app.

### Line 50

```python
    },
```

Runs one normal Python instruction as part of the app.

### Line 51

```python
    "long_hospitalization": {
```

Runs one normal Python instruction as part of the app.

### Line 52

```python
        "code": "551",
```

Runs one normal Python instruction as part of the app.

### Line 53

```python
        "label": "LT Hospitalization",
```

Runs one normal Python instruction as part of the app.

### Line 54

```python
        "type": "rate",
```

Runs one normal Python instruction as part of the app.

### Line 55

```python
        "description_words": ["hospitalizations", "1000", "long", "stay"],
```

Runs one normal Python instruction as part of the app.

### Line 56

```python
        "average_words": ["number", "hospitalizations", "1000", "long", "stay"],
```

Runs one normal Python instruction as part of the app.

### Line 57

```python
    },
```

Runs one normal Python instruction as part of the app.

### Line 58

```python
    "long_ed": {
```

Runs one normal Python instruction as part of the app.

### Line 59

```python
        "code": "552",
```

Runs one normal Python instruction as part of the app.

### Line 60

```python
        "label": "ED Visit",
```

Runs one normal Python instruction as part of the app.

### Line 61

```python
        "type": "rate",
```

Runs one normal Python instruction as part of the app.

### Line 62

```python
        "description_words": ["outpatient", "emergency", "1000", "long", "stay"],
```

Runs one normal Python instruction as part of the app.

### Line 63

```python
        "average_words": ["number", "outpatient", "emergency", "1000", "long", "stay"],
```

Runs one normal Python instruction as part of the app.

### Line 64

```python
    },
```

Runs one normal Python instruction as part of the app.

### Line 65

```python
}
```

Runs one normal Python instruction as part of the app.

### Line 66

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 67

```python
HOSPITALIZATION_ED_LABELS = [
```

Defines a constant, which is a fixed value the app reuses in many places.

### Line 68

```python
    "Short Term Hospitalization",
```

Runs one normal Python instruction as part of the app.

### Line 69

```python
    "STR National Avg. for Hospitalization",
```

Runs one normal Python instruction as part of the app.

### Line 70

```python
    "STR State National Avg. for Hospitalization",
```

Runs one normal Python instruction as part of the app.

### Line 71

```python
    "STR ED Visit",
```

Runs one normal Python instruction as part of the app.

### Line 72

```python
    "STR ED Visits National Avg.",
```

Runs one normal Python instruction as part of the app.

### Line 73

```python
    "STR ED Visits State Avg.",
```

Runs one normal Python instruction as part of the app.

### Line 74

```python
    "LT Hospitalization",
```

Runs one normal Python instruction as part of the app.

### Line 75

```python
    "LT National Avg. for Hospitalization",
```

Runs one normal Python instruction as part of the app.

### Line 76

```python
    "LT State National Avg. for Hospitalization",
```

Runs one normal Python instruction as part of the app.

### Line 77

```python
    "ED Visit",
```

Runs one normal Python instruction as part of the app.

### Line 78

```python
    "LT ED Visits National Avg.",
```

Runs one normal Python instruction as part of the app.

### Line 79

```python
    "LT ED Visits State Avg.",
```

Runs one normal Python instruction as part of the app.

### Line 80

```python
]
```

Runs one normal Python instruction as part of the app.

### Line 81

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 82

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 83

```python
@dataclass
```

Marks the next class as a simple data container.

### Line 84

```python
class ManualInputs:
```

Defines a small container for related values.

### Line 85

```python
    """Values Medelite staff type manually because CMS does not store them."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 86

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 87

```python
    facility_name_override: str = ""
```

Creates or updates a variable that the next lines will use.

### Line 88

```python
    emr: str = ""
```

Creates or updates a variable that the next lines will use.

### Line 89

```python
    current_census: str = ""
```

Creates or updates a variable that the next lines will use.

### Line 90

```python
    patient_type: str = ""
```

Creates or updates a variable that the next lines will use.

### Line 91

```python
    previous_coverage: str = "No"
```

Creates or updates a variable that the next lines will use.

### Line 92

```python
    previous_provider_performance: str = ""
```

Creates or updates a variable that the next lines will use.

### Line 93

```python
    medical_coverage: str = ""
```

Creates or updates a variable that the next lines will use.

### Line 94

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 95

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 96

```python
@dataclass
```

Marks the next class as a simple data container.

### Line 97

```python
class CmsPayload:
```

Defines a small container for related values.

### Line 98

```python
    """Values returned by CMS or by the fake demo data."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 99

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 100

```python
    ccn: str
```

Runs one normal Python instruction as part of the app.

### Line 101

```python
    provider: Dict[str, Any]
```

Runs one normal Python instruction as part of the app.

### Line 102

```python
    claims_rows: List[Dict[str, Any]]
```

Runs one normal Python instruction as part of the app.

### Line 103

```python
    state_average: Dict[str, Any]
```

Runs one normal Python instruction as part of the app.

### Line 104

```python
    national_average: Dict[str, Any]
```

Runs one normal Python instruction as part of the app.

### Line 105

```python
    warnings: List[str]
```

Runs one normal Python instruction as part of the app.

### Line 106

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 107

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 108

```python
def normalize_key(value: Any) -> str:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 109

```python
    """Turn a messy column name into a simple comparable key."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 110

```python
    return re.sub(r"_+", "_", re.sub(r"[^a-z0-9]+", "_", str(value or "").lower())).strip("_")
```

Sends the final answer from this function back to the rest of the app.

### Line 111

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 112

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 113

```python
def normalize_text(value: Any) -> str:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 114

```python
    """Turn text into lower-case words so keyword matching is easier."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 115

```python
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", str(value or "").lower())).strip()
```

Sends the final answer from this function back to the rest of the app.

### Line 116

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 117

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 118

```python
def is_missing(value: Any) -> bool:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 119

```python
    """Return True when a value is empty, None, or only spaces."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 120

```python
    return value is None or str(value).strip() == ""
```

Sends the final answer from this function back to the rest of the app.

### Line 121

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 122

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 123

```python
def display_value(value: Any) -> str:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 124

```python
    """Return a friendly value for the report table."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 125

```python
    return NOT_AVAILABLE if is_missing(value) else str(value).strip()
```

Sends the final answer from this function back to the rest of the app.

### Line 126

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 127

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 128

```python
def get_any(row: Dict[str, Any], possible_names: Iterable[str]) -> Any:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 129

```python
    """Try several possible CMS column names and return the first value found."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 130

```python
    if not row:
```

Checks a condition so the app can choose the right path.

### Line 131

```python
        return None
```

Sends the final answer from this function back to the rest of the app.

### Line 132

```python
    normalized_row = {normalize_key(key): value for key, value in row.items()}
```

Creates or updates a variable that the next lines will use.

### Line 133

```python
    for name in possible_names:
```

Starts a loop so the app can repeat the same action for several items.

### Line 134

```python
        if name in row:
```

Checks a condition so the app can choose the right path.

### Line 135

```python
            return row[name]
```

Sends the final answer from this function back to the rest of the app.

### Line 136

```python
        normalized_name = normalize_key(name)
```

Creates or updates a variable that the next lines will use.

### Line 137

```python
        if normalized_name in normalized_row:
```

Checks a condition so the app can choose the right path.

### Line 138

```python
            return normalized_row[normalized_name]
```

Sends the final answer from this function back to the rest of the app.

### Line 139

```python
    return None
```

Sends the final answer from this function back to the rest of the app.

### Line 140

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 141

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 142

```python
def find_column_by_words(row: Dict[str, Any], required_words: Iterable[str]) -> Any:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 143

```python
    """Find a column whose name contains every word in required_words."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 144

```python
    required = [normalize_text(word) for word in required_words]
```

Creates or updates a variable that the next lines will use.

### Line 145

```python
    for key, value in row.items():
```

Starts a loop so the app can repeat the same action for several items.

### Line 146

```python
        key_text = normalize_text(key)
```

Creates or updates a variable that the next lines will use.

### Line 147

```python
        if all(word in key_text for word in required):
```

Checks a condition so the app can choose the right path.

### Line 148

```python
            return value
```

Sends the final answer from this function back to the rest of the app.

### Line 149

```python
    return None
```

Sends the final answer from this function back to the rest of the app.

### Line 150

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 151

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 152

```python
def clean_number(value: Any) -> Optional[float]:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 153

```python
    """Convert values like '18.7%' or '1,200' into a Python number."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 154

```python
    if is_missing(value):
```

Checks a condition so the app can choose the right path.

### Line 155

```python
        return None
```

Sends the final answer from this function back to the rest of the app.

### Line 156

```python
    cleaned = str(value).replace(",", "").replace("%", "").strip()
```

Creates or updates a variable that the next lines will use.

### Line 157

```python
    try:
```

Starts protected code where something might fail, such as an API request.

### Line 158

```python
        return float(cleaned)
```

Sends the final answer from this function back to the rest of the app.

### Line 159

```python
    except ValueError:
```

Handles an error gracefully instead of letting the app crash.

### Line 160

```python
        return None
```

Sends the final answer from this function back to the rest of the app.

### Line 161

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 162

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 163

```python
def trim_number(value: Any, digits: int = 2) -> str:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 164

```python
    """Format a number without unnecessary trailing zeros."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 165

```python
    number = clean_number(value)
```

Creates or updates a variable that the next lines will use.

### Line 166

```python
    if number is None:
```

Checks a condition so the app can choose the right path.

### Line 167

```python
        return display_value(value)
```

Sends the final answer from this function back to the rest of the app.

### Line 168

```python
    return f"{number:.{digits}f}".rstrip("0").rstrip(".")
```

Sends the final answer from this function back to the rest of the app.

### Line 169

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 170

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 171

```python
def format_metric_value(value: Any, metric_type: str) -> str:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 172

```python
    """Format percentages with a percent sign and rates as plain numbers."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 173

```python
    if is_missing(value):
```

Checks a condition so the app can choose the right path.

### Line 174

```python
        return NOT_AVAILABLE
```

Sends the final answer from this function back to the rest of the app.

### Line 175

```python
    number = clean_number(value)
```

Creates or updates a variable that the next lines will use.

### Line 176

```python
    if number is None:
```

Checks a condition so the app can choose the right path.

### Line 177

```python
        return display_value(value)
```

Sends the final answer from this function back to the rest of the app.

### Line 178

```python
    if metric_type == "percent":
```

Checks a condition so the app can choose the right path.

### Line 179

```python
        return f"{trim_number(number, 1)}%"
```

Sends the final answer from this function back to the rest of the app.

### Line 180

```python
    return trim_number(number, 2)
```

Sends the final answer from this function back to the rest of the app.

### Line 181

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 182

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 183

```python
def validate_ccn(raw_ccn: Any) -> str:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 184

```python
    """Clean and validate the CMS Certification Number entered by the user."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 185

```python
    ccn = re.sub(r"[^a-zA-Z0-9]", "", str(raw_ccn or "")).upper()
```

Creates or updates a variable that the next lines will use.

### Line 186

```python
    if not ccn:
```

Checks a condition so the app can choose the right path.

### Line 187

```python
        raise ValueError("Please enter a CMS Certification Number before lookup.")
```

Stops the current step and shows a clear error message.

### Line 188

```python
    if len(ccn) != 6:
```

Checks a condition so the app can choose the right path.

### Line 189

```python
        raise ValueError("A CCN must be exactly 6 letters/numbers. Keep leading zeros if present.")
```

Stops the current step and shows a clear error message.

### Line 190

```python
    return ccn
```

Sends the final answer from this function back to the rest of the app.

### Line 191

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 192

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 193

```python
def build_query_url(dataset_id: str, conditions: List[Dict[str, str]], limit: int = 100) -> str:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 194

```python
    """Build the CMS Provider Data Catalog API URL."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 195

```python
    from urllib.parse import urlencode
```

Imports specific tools from another package or from our own Python file.

### Line 196

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 197

```python
    params: Dict[str, str] = {"limit": str(limit)}
```

Creates or updates a variable that the next lines will use.

### Line 198

```python
    for index, condition in enumerate(conditions):
```

Starts a loop so the app can repeat the same action for several items.

### Line 199

```python
        params[f"conditions[{index}][property]"] = condition["property"]
```

Creates or updates a variable that the next lines will use.

### Line 200

```python
        params[f"conditions[{index}][value]"] = condition["value"]
```

Creates or updates a variable that the next lines will use.

### Line 201

```python
        params[f"conditions[{index}][operator]"] = condition.get("operator", "=")
```

Creates or updates a variable that the next lines will use.

### Line 202

```python
    return f"{API_ROOT}/{dataset_id}/0?{urlencode(params)}"
```

Sends the final answer from this function back to the rest of the app.

### Line 203

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 204

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 205

```python
def parse_rows(json_payload: Any) -> List[Dict[str, Any]]:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 206

```python
    """Accept several common CMS response shapes and return a plain list of rows."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 207

```python
    if isinstance(json_payload, list):
```

Checks a condition so the app can choose the right path.

### Line 208

```python
        return json_payload
```

Sends the final answer from this function back to the rest of the app.

### Line 209

```python
    if isinstance(json_payload, dict):
```

Checks a condition so the app can choose the right path.

### Line 210

```python
        for key in ("results", "data", "records", "rows"):
```

Starts a loop so the app can repeat the same action for several items.

### Line 211

```python
            if isinstance(json_payload.get(key), list):
```

Checks a condition so the app can choose the right path.

### Line 212

```python
                return json_payload[key]
```

Sends the final answer from this function back to the rest of the app.

### Line 213

```python
    return []
```

Sends the final answer from this function back to the rest of the app.

### Line 214

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 215

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 216

```python
def query_cms_dataset(dataset_id: str, conditions: List[Dict[str, str]], label: str, limit: int = 100) -> List[Dict[str, Any]]:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 217

```python
    """Call one CMS dataset and return rows, or raise a clear error."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 218

```python
    url = build_query_url(dataset_id, conditions, limit)
```

Creates or updates a variable that the next lines will use.

### Line 219

```python
    response = requests.get(url, timeout=18)
```

Calls the CMS API over the internet to retrieve public data.

### Line 220

```python
    if not response.ok:
```

Checks a condition so the app can choose the right path.

### Line 221

```python
        raise RuntimeError(f"{label} failed with HTTP {response.status_code}.")
```

Stops the current step and shows a clear error message.

### Line 222

```python
    return parse_rows(response.json())
```

Sends the final answer from this function back to the rest of the app.

### Line 223

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 224

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 225

```python
def fetch_cms_payload(ccn: str) -> CmsPayload:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 226

```python
    """Fetch provider info, claims metrics, state averages, and national averages from CMS."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 227

```python
    clean_ccn = validate_ccn(ccn)
```

Creates or updates a variable that the next lines will use.

### Line 228

```python
    provider_rows = query_cms_dataset(
```

Creates or updates a variable that the next lines will use.

### Line 229

```python
        DATASETS["provider_info"],
```

Runs one normal Python instruction as part of the app.

### Line 230

```python
        [{"property": "cms_certification_number_ccn", "value": clean_ccn}],
```

Runs one normal Python instruction as part of the app.

### Line 231

```python
        "Provider Information lookup",
```

Runs one normal Python instruction as part of the app.

### Line 232

```python
        limit=5,
```

Creates or updates a variable that the next lines will use.

### Line 233

```python
    )
```

Runs one normal Python instruction as part of the app.

### Line 234

```python
    if not provider_rows:
```

Checks a condition so the app can choose the right path.

### Line 235

```python
        raise RuntimeError(f"No active nursing home was found in CMS for CCN {clean_ccn}.")
```

Stops the current step and shows a clear error message.

### Line 236

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 237

```python
    provider = provider_rows[0]
```

Creates or updates a variable that the next lines will use.

### Line 238

```python
    state = display_value(get_any(provider, ["state", "State"]))
```

Creates or updates a variable that the next lines will use.

### Line 239

```python
    warnings: List[str] = []
```

Creates or updates a variable that the next lines will use.

### Line 240

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 241

```python
    try:
```

Starts protected code where something might fail, such as an API request.

### Line 242

```python
        claims_rows = query_cms_dataset(
```

Creates or updates a variable that the next lines will use.

### Line 243

```python
            DATASETS["claims_quality"],
```

Runs one normal Python instruction as part of the app.

### Line 244

```python
            [{"property": "cms_certification_number_ccn", "value": clean_ccn}],
```

Runs one normal Python instruction as part of the app.

### Line 245

```python
            "Claims Quality Measures lookup",
```

Runs one normal Python instruction as part of the app.

### Line 246

```python
            limit=50,
```

Creates or updates a variable that the next lines will use.

### Line 247

```python
        )
```

Runs one normal Python instruction as part of the app.

### Line 248

```python
    except Exception as exc:
```

Handles an error gracefully instead of letting the app crash.

### Line 249

```python
        claims_rows = []
```

Creates or updates a variable that the next lines will use.

### Line 250

```python
        warnings.append(f"Claims quality data could not be loaded: {exc}")
```

Runs one normal Python instruction as part of the app.

### Line 251

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 252

```python
    try:
```

Starts protected code where something might fail, such as an API request.

### Line 253

```python
        state_average_rows = query_cms_dataset(
```

Creates or updates a variable that the next lines will use.

### Line 254

```python
            DATASETS["state_averages"],
```

Runs one normal Python instruction as part of the app.

### Line 255

```python
            [{"property": "state_or_nation", "value": state}],
```

Runs one normal Python instruction as part of the app.

### Line 256

```python
            f"State averages lookup for {state}",
```

Runs one normal Python instruction as part of the app.

### Line 257

```python
            limit=5,
```

Creates or updates a variable that the next lines will use.

### Line 258

```python
        )
```

Runs one normal Python instruction as part of the app.

### Line 259

```python
    except Exception as exc:
```

Handles an error gracefully instead of letting the app crash.

### Line 260

```python
        state_average_rows = []
```

Creates or updates a variable that the next lines will use.

### Line 261

```python
        warnings.append(f"State averages could not be loaded: {exc}")
```

Runs one normal Python instruction as part of the app.

### Line 262

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 263

```python
    try:
```

Starts protected code where something might fail, such as an API request.

### Line 264

```python
        national_average_rows = query_cms_dataset(
```

Creates or updates a variable that the next lines will use.

### Line 265

```python
            DATASETS["state_averages"],
```

Runs one normal Python instruction as part of the app.

### Line 266

```python
            [{"property": "state_or_nation", "value": "NATION"}],
```

Runs one normal Python instruction as part of the app.

### Line 267

```python
            "National averages lookup",
```

Runs one normal Python instruction as part of the app.

### Line 268

```python
            limit=5,
```

Creates or updates a variable that the next lines will use.

### Line 269

```python
        )
```

Runs one normal Python instruction as part of the app.

### Line 270

```python
    except Exception as exc:
```

Handles an error gracefully instead of letting the app crash.

### Line 271

```python
        national_average_rows = []
```

Creates or updates a variable that the next lines will use.

### Line 272

```python
        warnings.append(f"National averages could not be loaded: {exc}")
```

Runs one normal Python instruction as part of the app.

### Line 273

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 274

```python
    if not claims_rows:
```

Checks a condition so the app can choose the right path.

### Line 275

```python
        warnings.append("No claims rows were returned; hospitalization/ED facility values may show as Not available.")
```

Runs one normal Python instruction as part of the app.

### Line 276

```python
    if not state_average_rows:
```

Checks a condition so the app can choose the right path.

### Line 277

```python
        warnings.append("No state average row was returned; state benchmarks may show as Not available.")
```

Runs one normal Python instruction as part of the app.

### Line 278

```python
    if not national_average_rows:
```

Checks a condition so the app can choose the right path.

### Line 279

```python
        warnings.append("No national average row was returned; national benchmarks may show as Not available.")
```

Runs one normal Python instruction as part of the app.

### Line 280

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 281

```python
    return CmsPayload(
```

Sends the final answer from this function back to the rest of the app.

### Line 282

```python
        ccn=clean_ccn,
```

Creates or updates a variable that the next lines will use.

### Line 283

```python
        provider=provider,
```

Creates or updates a variable that the next lines will use.

### Line 284

```python
        claims_rows=claims_rows,
```

Creates or updates a variable that the next lines will use.

### Line 285

```python
        state_average=state_average_rows[0] if state_average_rows else {},
```

Creates or updates a variable that the next lines will use.

### Line 286

```python
        national_average=national_average_rows[0] if national_average_rows else {},
```

Creates or updates a variable that the next lines will use.

### Line 287

```python
        warnings=warnings,
```

Creates or updates a variable that the next lines will use.

### Line 288

```python
    )
```

Runs one normal Python instruction as part of the app.

### Line 289

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 290

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 291

```python
def find_claim_measure(claims_rows: List[Dict[str, Any]], metric_definition: Dict[str, Any]) -> Dict[str, Any]:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 292

```python
    """Find the CMS claims row for one hospitalization or ED metric."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 293

```python
    for row in claims_rows:
```

Starts a loop so the app can repeat the same action for several items.

### Line 294

```python
        code = str(get_any(row, ["measure_code", "Measure Code"]) or "").strip()
```

Creates or updates a variable that the next lines will use.

### Line 295

```python
        if code == metric_definition["code"]:
```

Checks a condition so the app can choose the right path.

### Line 296

```python
            return row
```

Sends the final answer from this function back to the rest of the app.

### Line 297

```python
    for row in claims_rows:
```

Starts a loop so the app can repeat the same action for several items.

### Line 298

```python
        description = normalize_text(get_any(row, ["measure_description", "Measure Description", "description"]))
```

Creates or updates a variable that the next lines will use.

### Line 299

```python
        if all(word in description for word in metric_definition["description_words"]):
```

Checks a condition so the app can choose the right path.

### Line 300

```python
            return row
```

Sends the final answer from this function back to the rest of the app.

### Line 301

```python
    return {}
```

Sends the final answer from this function back to the rest of the app.

### Line 302

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 303

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 304

```python
def extract_claim_score(row: Dict[str, Any], metric_type: str) -> str:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 305

```python
    """Extract the main score from a CMS claims row."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 306

```python
    raw_score = get_any(
```

Creates or updates a variable that the next lines will use.

### Line 307

```python
        row,
```

Runs one normal Python instruction as part of the app.

### Line 308

```python
        [
```

Runs one normal Python instruction as part of the app.

### Line 309

```python
            "adjusted_score",
```

Runs one normal Python instruction as part of the app.

### Line 310

```python
            "Adjusted Score",
```

Runs one normal Python instruction as part of the app.

### Line 311

```python
            "risk_adjusted_score",
```

Runs one normal Python instruction as part of the app.

### Line 312

```python
            "risk-adjusted_score",
```

Runs one normal Python instruction as part of the app.

### Line 313

```python
            "score",
```

Runs one normal Python instruction as part of the app.

### Line 314

```python
            "Score",
```

Runs one normal Python instruction as part of the app.

### Line 315

```python
            "observed_score",
```

Runs one normal Python instruction as part of the app.

### Line 316

```python
            "Observed Score",
```

Runs one normal Python instruction as part of the app.

### Line 317

```python
        ],
```

Runs one normal Python instruction as part of the app.

### Line 318

```python
    )
```

Runs one normal Python instruction as part of the app.

### Line 319

```python
    return format_metric_value(raw_score, metric_type)
```

Sends the final answer from this function back to the rest of the app.

### Line 320

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 321

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 322

```python
def extract_average_score(row: Dict[str, Any], metric_definition: Dict[str, Any]) -> str:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 323

```python
    """Find the matching benchmark value in the State/US Averages row."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 324

```python
    raw_average = find_column_by_words(row, metric_definition["average_words"])
```

Creates or updates a variable that the next lines will use.

### Line 325

```python
    return format_metric_value(raw_average, metric_definition["type"])
```

Sends the final answer from this function back to the rest of the app.

### Line 326

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 327

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 328

```python
def build_report(payload: CmsPayload, manual: ManualInputs) -> Dict[str, Any]:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 329

```python
    """Combine CMS data and Medelite manual inputs into one final report object."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 330

```python
    provider = payload.provider
```

Creates or updates a variable that the next lines will use.

### Line 331

```python
    state = display_value(get_any(provider, ["state", "State"]))
```

Creates or updates a variable that the next lines will use.

### Line 332

```python
    address = display_value(get_any(provider, ["provider_address", "Provider Address", "address"]))
```

Creates or updates a variable that the next lines will use.

### Line 333

```python
    city = display_value(get_any(provider, ["city_town", "City/Town", "city"]))
```

Creates or updates a variable that the next lines will use.

### Line 334

```python
    location_from_cms = display_value(get_any(provider, ["location", "Location"]))
```

Creates or updates a variable that the next lines will use.

### Line 335

```python
    location = f"{address}, {city}, {state}" if NOT_AVAILABLE not in (address, city, state) else location_from_cms
```

Creates or updates a variable that the next lines will use.

### Line 336

```python
    legal_name = display_value(get_any(provider, ["provider_name", "Provider Name", "legal_business_name", "Legal Business Name"]))
```

Creates or updates a variable that the next lines will use.

### Line 337

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 338

```python
    metrics: Dict[str, str] = {}
```

Creates or updates a variable that the next lines will use.

### Line 339

```python
    for key, definition in METRIC_DEFINITIONS.items():
```

Starts a loop so the app can repeat the same action for several items.

### Line 340

```python
        claim_row = find_claim_measure(payload.claims_rows, definition)
```

Creates or updates a variable that the next lines will use.

### Line 341

```python
        metrics[key] = extract_claim_score(claim_row, definition["type"])
```

Creates or updates a variable that the next lines will use.

### Line 342

```python
        metrics[f"{key}_state"] = extract_average_score(payload.state_average, definition)
```

Creates or updates a variable that the next lines will use.

### Line 343

```python
        metrics[f"{key}_national"] = extract_average_score(payload.national_average, definition)
```

Creates or updates a variable that the next lines will use.

### Line 344

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 345

```python
    rows: List[Tuple[str, str]] = [
```

Creates or updates a variable that the next lines will use.

### Line 346

```python
        ("Name of Facility", manual.facility_name_override or legal_name),
```

Runs one normal Python instruction as part of the app.

### Line 347

```python
        ("Location", location),
```

Runs one normal Python instruction as part of the app.

### Line 348

```python
        ("EMR", display_value(manual.emr)),
```

Runs one normal Python instruction as part of the app.

### Line 349

```python
        ("Census Capacity", display_value(get_any(provider, ["number_of_certified_beds", "Number of Certified Beds"]))),
```

Runs one normal Python instruction as part of the app.

### Line 350

```python
        ("Current Census", display_value(manual.current_census)),
```

Runs one normal Python instruction as part of the app.

### Line 351

```python
        ("Type of Patient", display_value(manual.patient_type)),
```

Runs one normal Python instruction as part of the app.

### Line 352

```python
        ("Previous Coverage from Medelite", display_value(manual.previous_coverage)),
```

Runs one normal Python instruction as part of the app.

### Line 353

```python
        ("Previous Provider Performance from Medelite", display_value(manual.previous_provider_performance)),
```

Runs one normal Python instruction as part of the app.

### Line 354

```python
        ("Medical Coverage", display_value(manual.medical_coverage)),
```

Runs one normal Python instruction as part of the app.

### Line 355

```python
        ("Overall Star Rating", display_value(get_any(provider, ["overall_rating", "Overall Rating"]))),
```

Runs one normal Python instruction as part of the app.

### Line 356

```python
        ("Health Inspection", display_value(get_any(provider, ["health_inspection_rating", "Health Inspection Rating"]))),
```

Runs one normal Python instruction as part of the app.

### Line 357

```python
        ("Staffing", display_value(get_any(provider, ["staffing_rating", "Staffing Rating"]))),
```

Runs one normal Python instruction as part of the app.

### Line 358

```python
        ("Quality of Resident Care", display_value(get_any(provider, ["qm_rating", "QM Rating", "quality_measure_rating"]))),
```

Runs one normal Python instruction as part of the app.

### Line 359

```python
        ("Short Term Hospitalization", metrics["short_hospitalization"]),
```

Runs one normal Python instruction as part of the app.

### Line 360

```python
        ("STR National Avg. for Hospitalization", metrics["short_hospitalization_national"]),
```

Runs one normal Python instruction as part of the app.

### Line 361

```python
        ("STR State National Avg. for Hospitalization", metrics["short_hospitalization_state"]),
```

Runs one normal Python instruction as part of the app.

### Line 362

```python
        ("STR ED Visit", metrics["short_ed"]),
```

Runs one normal Python instruction as part of the app.

### Line 363

```python
        ("STR ED Visits National Avg.", metrics["short_ed_national"]),
```

Runs one normal Python instruction as part of the app.

### Line 364

```python
        ("STR ED Visits State Avg.", metrics["short_ed_state"]),
```

Runs one normal Python instruction as part of the app.

### Line 365

```python
        ("LT Hospitalization", metrics["long_hospitalization"]),
```

Runs one normal Python instruction as part of the app.

### Line 366

```python
        ("LT National Avg. for Hospitalization", metrics["long_hospitalization_national"]),
```

Runs one normal Python instruction as part of the app.

### Line 367

```python
        ("LT State National Avg. for Hospitalization", metrics["long_hospitalization_state"]),
```

Runs one normal Python instruction as part of the app.

### Line 368

```python
        ("ED Visit", metrics["long_ed"]),
```

Runs one normal Python instruction as part of the app.

### Line 369

```python
        ("LT ED Visits National Avg.", metrics["long_ed_national"]),
```

Runs one normal Python instruction as part of the app.

### Line 370

```python
        ("LT ED Visits State Avg.", metrics["long_ed_state"]),
```

Runs one normal Python instruction as part of the app.

### Line 371

```python
    ]
```

Runs one normal Python instruction as part of the app.

### Line 372

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 373

```python
    benchmarks = [
```

Creates or updates a variable that the next lines will use.

### Line 374

```python
        {"Metric": "Short-term hospitalization", "Facility": metrics["short_hospitalization"], "State": metrics["short_hospitalization_state"], "Nation": metrics["short_hospitalization_national"]},
```

Runs one normal Python instruction as part of the app.

### Line 375

```python
        {"Metric": "Short-stay ED visits", "Facility": metrics["short_ed"], "State": metrics["short_ed_state"], "Nation": metrics["short_ed_national"]},
```

Runs one normal Python instruction as part of the app.

### Line 376

```python
        {"Metric": "Long-term hospitalization", "Facility": metrics["long_hospitalization"], "State": metrics["long_hospitalization_state"], "Nation": metrics["long_hospitalization_national"]},
```

Runs one normal Python instruction as part of the app.

### Line 377

```python
        {"Metric": "Long-stay ED visits", "Facility": metrics["long_ed"], "State": metrics["long_ed_state"], "Nation": metrics["long_ed_national"]},
```

Runs one normal Python instruction as part of the app.

### Line 378

```python
    ]
```

Runs one normal Python instruction as part of the app.

### Line 379

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 380

```python
    source_url = f"https://www.medicare.gov/care-compare/details/nursing-home/{payload.ccn}/view-all?state={state}"
```

Creates or updates a variable that the next lines will use.

### Line 381

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 382

```python
    return {
```

Sends the final answer from this function back to the rest of the app.

### Line 383

```python
        "ccn": payload.ccn,
```

Runs one normal Python instruction as part of the app.

### Line 384

```python
        "state": state,
```

Runs one normal Python instruction as part of the app.

### Line 385

```python
        "source_url": source_url,
```

Runs one normal Python instruction as part of the app.

### Line 386

```python
        "generated_at": datetime.now().strftime("%Y-%m-%d %I:%M %p"),
```

Runs one normal Python instruction as part of the app.

### Line 387

```python
        "warnings": payload.warnings,
```

Runs one normal Python instruction as part of the app.

### Line 388

```python
        "rows": rows,
```

Runs one normal Python instruction as part of the app.

### Line 389

```python
        "benchmarks": benchmarks,
```

Runs one normal Python instruction as part of the app.

### Line 390

```python
    }
```

Runs one normal Python instruction as part of the app.

### Line 391

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 392

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 393

```python
def fake_manual_inputs() -> ManualInputs:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 394

```python
    """Return fake Medelite-only values for demo mode."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 395

```python
    return ManualInputs(
```

Sends the final answer from this function back to the rest of the app.

### Line 396

```python
        facility_name_override="Sample Valley - Medelite Pilot",
```

Creates or updates a variable that the next lines will use.

### Line 397

```python
        emr="PCC",
```

Creates or updates a variable that the next lines will use.

### Line 398

```python
        current_census="154",
```

Creates or updates a variable that the next lines will use.

### Line 399

```python
        patient_type="Long-term & Short-term",
```

Creates or updates a variable that the next lines will use.

### Line 400

```python
        previous_coverage="Yes",
```

Creates or updates a variable that the next lines will use.

### Line 401

```python
        previous_provider_performance="About 28 patients/day",
```

Creates or updates a variable that the next lines will use.

### Line 402

```python
        medical_coverage="PCP, Optometry, Podiatry",
```

Creates or updates a variable that the next lines will use.

### Line 403

```python
    )
```

Runs one normal Python instruction as part of the app.

### Line 404

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 405

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 406

```python
def fake_cms_payload() -> CmsPayload:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 407

```python
    """Return fake CMS-style values so the app can be demonstrated without internet."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 408

```python
    return CmsPayload(
```

Sends the final answer from this function back to the rest of the app.

### Line 409

```python
        ccn="999999",
```

Creates or updates a variable that the next lines will use.

### Line 410

```python
        provider={
```

Creates or updates a variable that the next lines will use.

### Line 411

```python
            "cms_certification_number_ccn": "999999",
```

Runs one normal Python instruction as part of the app.

### Line 412

```python
            "provider_name": "Sample Valley Skilled Nursing and Rehab Center",
```

Runs one normal Python instruction as part of the app.

### Line 413

```python
            "provider_address": "100 Care Way",
```

Runs one normal Python instruction as part of the app.

### Line 414

```python
            "city_town": "Example City",
```

Runs one normal Python instruction as part of the app.

### Line 415

```python
            "state": "NY",
```

Runs one normal Python instruction as part of the app.

### Line 416

```python
            "number_of_certified_beds": "180",
```

Runs one normal Python instruction as part of the app.

### Line 417

```python
            "overall_rating": "3",
```

Runs one normal Python instruction as part of the app.

### Line 418

```python
            "health_inspection_rating": "2",
```

Runs one normal Python instruction as part of the app.

### Line 419

```python
            "staffing_rating": "4",
```

Runs one normal Python instruction as part of the app.

### Line 420

```python
            "qm_rating": "5",
```

Runs one normal Python instruction as part of the app.

### Line 421

```python
        },
```

Runs one normal Python instruction as part of the app.

### Line 422

```python
        claims_rows=[
```

Creates or updates a variable that the next lines will use.

### Line 423

```python
            {"measure_code": "521", "measure_description": "Percentage of short stay residents who were rehospitalized after a nursing home admission", "adjusted_score": "17.4"},
```

Runs one normal Python instruction as part of the app.

### Line 424

```python
            {"measure_code": "522", "measure_description": "Percentage of short stay residents who had an outpatient emergency department visit", "adjusted_score": "10.8"},
```

Runs one normal Python instruction as part of the app.

### Line 425

```python
            {"measure_code": "551", "measure_description": "Number of hospitalizations per 1000 long-stay resident days", "adjusted_score": "1.42"},
```

Runs one normal Python instruction as part of the app.

### Line 426

```python
            {"measure_code": "552", "measure_description": "Number of outpatient emergency department visits per 1000 long-stay resident days", "adjusted_score": "4.90"},
```

Runs one normal Python instruction as part of the app.

### Line 427

```python
        ],
```

Runs one normal Python instruction as part of the app.

### Line 428

```python
        state_average={
```

Creates or updates a variable that the next lines will use.

### Line 429

```python
            "state_or_nation": "NY",
```

Runs one normal Python instruction as part of the app.

### Line 430

```python
            "Percentage of short stay residents who were rehospitalized after a nursing home admission": "20.2",
```

Runs one normal Python instruction as part of the app.

### Line 431

```python
            "Percentage of short stay residents who had an outpatient emergency department visit": "12.6",
```

Runs one normal Python instruction as part of the app.

### Line 432

```python
            "Number of hospitalizations per 1000 long-stay resident days": "1.70",
```

Runs one normal Python instruction as part of the app.

### Line 433

```python
            "Number of outpatient emergency department visits per 1000 long-stay resident days": "5.80",
```

Runs one normal Python instruction as part of the app.

### Line 434

```python
        },
```

Runs one normal Python instruction as part of the app.

### Line 435

```python
        national_average={
```

Creates or updates a variable that the next lines will use.

### Line 436

```python
            "state_or_nation": "NATION",
```

Runs one normal Python instruction as part of the app.

### Line 437

```python
            "Percentage of short stay residents who were rehospitalized after a nursing home admission": "21.5",
```

Runs one normal Python instruction as part of the app.

### Line 438

```python
            "Percentage of short stay residents who had an outpatient emergency department visit": "11.6",
```

Runs one normal Python instruction as part of the app.

### Line 439

```python
            "Number of hospitalizations per 1000 long-stay resident days": "1.65",
```

Runs one normal Python instruction as part of the app.

### Line 440

```python
            "Number of outpatient emergency department visits per 1000 long-stay resident days": "5.25",
```

Runs one normal Python instruction as part of the app.

### Line 441

```python
        },
```

Runs one normal Python instruction as part of the app.

### Line 442

```python
        warnings=[],
```

Creates or updates a variable that the next lines will use.

### Line 443

```python
    )
```

Runs one normal Python instruction as part of the app.

### Line 444

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 445

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 446

```python
def report_rows_as_markdown(report: Dict[str, Any]) -> str:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 447

```python
    """Create a plain-text markdown preview of the final report."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 448

```python
    lines = ["# INFINITE - Managed by MEDELITE", "", "## FACILITY ASSESSMENT SNAPSHOT", f"State: {report['state']}", ""]
```

Creates or updates a variable that the next lines will use.

### Line 449

```python
    lines.append("| Field | Value |")
```

Runs one normal Python instruction as part of the app.

### Line 450

```python
    lines.append("|---|---|")
```

Runs one normal Python instruction as part of the app.

### Line 451

```python
    for label, value in report["rows"]:
```

Starts a loop so the app can repeat the same action for several items.

### Line 452

```python
        lines.append(f"| {label} | {value} |")
```

Runs one normal Python instruction as part of the app.

### Line 453

```python
    lines.append("")
```

Runs one normal Python instruction as part of the app.

### Line 454

```python
    lines.append(f"Medicare source: {report['source_url']}")
```

Runs one normal Python instruction as part of the app.

### Line 455

```python
    lines.append(f"Generated: {report['generated_at']}")
```

Runs one normal Python instruction as part of the app.

### Line 456

```python
    return "\n".join(lines)
```

Sends the final answer from this function back to the rest of the app.

### Line 457

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 458

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 459

```python
def _make_reportlab_table(rows: List[Tuple[str, str]]) -> Table:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 460

```python
    """Create the two-column PDF table."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 461

```python
    table_data = [[Paragraph(f"<b>{label}</b>"), Paragraph(str(value))] for label, value in rows]
```

Creates or updates a variable that the next lines will use.

### Line 462

```python
    table = Table(table_data, colWidths=[3.25 * inch, 3.25 * inch], repeatRows=0)
```

Creates a table for the report output.

### Line 463

```python
    style_commands = [
```

Creates or updates a variable that the next lines will use.

### Line 464

```python
        ("GRID", (0, 0), (-1, -1), 0.55, colors.black),
```

Runs one normal Python instruction as part of the app.

### Line 465

```python
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
```

Runs one normal Python instruction as part of the app.

### Line 466

```python
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
```

Runs one normal Python instruction as part of the app.

### Line 467

```python
        ("FONTSIZE", (0, 0), (-1, -1), 8.6),
```

Runs one normal Python instruction as part of the app.

### Line 468

```python
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
```

Runs one normal Python instruction as part of the app.

### Line 469

```python
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
```

Runs one normal Python instruction as part of the app.

### Line 470

```python
        ("TOPPADDING", (0, 0), (-1, -1), 5),
```

Runs one normal Python instruction as part of the app.

### Line 471

```python
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
```

Runs one normal Python instruction as part of the app.

### Line 472

```python
    ]
```

Runs one normal Python instruction as part of the app.

### Line 473

```python
    for index, (label, _) in enumerate(rows):
```

Starts a loop so the app can repeat the same action for several items.

### Line 474

```python
        if label in HOSPITALIZATION_ED_LABELS:
```

Checks a condition so the app can choose the right path.

### Line 475

```python
            style_commands.append(("BACKGROUND", (0, index), (0, index), colors.HexColor("#fff176")))
```

Runs one normal Python instruction as part of the app.

### Line 476

```python
    table.setStyle(TableStyle(style_commands))
```

Runs one normal Python instruction as part of the app.

### Line 477

```python
    return table
```

Sends the final answer from this function back to the rest of the app.

### Line 478

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 479

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 480

```python
def create_pdf_bytes(report: Dict[str, Any]) -> bytes:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 481

```python
    """Generate a polished PDF report and return it as bytes."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 482

```python
    buffer = BytesIO()
```

Creates or updates a variable that the next lines will use.

### Line 483

```python
    doc = SimpleDocTemplate(buffer, pagesize=letter, leftMargin=0.7 * inch, rightMargin=0.7 * inch, topMargin=0.55 * inch, bottomMargin=0.55 * inch)
```

Creates the PDF document structure in memory.

### Line 484

```python
    styles = getSampleStyleSheet()
```

Creates or updates a variable that the next lines will use.

### Line 485

```python
    title_style = ParagraphStyle("ReportTitle", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=15, alignment=1, spaceAfter=4)
```

Creates or updates a variable that the next lines will use.

### Line 486

```python
    brand_style = ParagraphStyle("Brand", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=22, textColor=colors.HexColor("#ec1894"), alignment=1, spaceAfter=0)
```

Creates or updates a variable that the next lines will use.

### Line 487

```python
    small_center = ParagraphStyle("SmallCenter", parent=styles["Normal"], alignment=1, fontSize=9, spaceAfter=8)
```

Creates or updates a variable that the next lines will use.

### Line 488

```python
    link_style = ParagraphStyle("Link", parent=styles["Normal"], fontSize=8.5, textColor=colors.HexColor("#2563eb"), alignment=1)
```

Creates or updates a variable that the next lines will use.

### Line 489

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 490

```python
    story = [
```

Creates or updates a variable that the next lines will use.

### Line 491

```python
        Paragraph("INFINITE", brand_style),
```

Runs one normal Python instruction as part of the app.

### Line 492

```python
        Paragraph("Managed by MEDELITE", small_center),
```

Runs one normal Python instruction as part of the app.

### Line 493

```python
        Paragraph("FACILITY ASSESSMENT SNAPSHOT", title_style),
```

Runs one normal Python instruction as part of the app.

### Line 494

```python
        Paragraph(report["state"], small_center),
```

Runs one normal Python instruction as part of the app.

### Line 495

```python
        _make_reportlab_table(report["rows"]),
```

Runs one normal Python instruction as part of the app.

### Line 496

```python
        Spacer(1, 0.14 * inch),
```

Runs one normal Python instruction as part of the app.

### Line 497

```python
        Paragraph(f'<link href="{report["source_url"]}">Official Medicare Care Compare Source for CCN {report["ccn"]}</link>', link_style),
```

Creates or updates a variable that the next lines will use.

### Line 498

```python
        Paragraph(f"Generated: {report['generated_at']}", small_center),
```

Runs one normal Python instruction as part of the app.

### Line 499

```python
    ]
```

Runs one normal Python instruction as part of the app.

### Line 500

```python
    doc.build(story)
```

Runs one normal Python instruction as part of the app.

### Line 501

```python
    return buffer.getvalue()
```

Sends the final answer from this function back to the rest of the app.

### Line 502

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 503

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 504

```python
def _add_hyperlink(paragraph, text: str, url: str) -> None:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 505

```python
    """Add a clickable hyperlink to a python-docx paragraph."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 506

```python
    part = paragraph.part
```

Creates or updates a variable that the next lines will use.

### Line 507

```python
    relationship_id = part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
```

Creates or updates a variable that the next lines will use.

### Line 508

```python
    hyperlink = OxmlElement("w:hyperlink")
```

Creates or updates a variable that the next lines will use.

### Line 509

```python
    hyperlink.set(qn("r:id"), relationship_id)
```

Runs one normal Python instruction as part of the app.

### Line 510

```python
    run = OxmlElement("w:r")
```

Creates or updates a variable that the next lines will use.

### Line 511

```python
    run_properties = OxmlElement("w:rPr")
```

Creates or updates a variable that the next lines will use.

### Line 512

```python
    color = OxmlElement("w:color")
```

Creates or updates a variable that the next lines will use.

### Line 513

```python
    color.set(qn("w:val"), "2563EB")
```

Runs one normal Python instruction as part of the app.

### Line 514

```python
    underline = OxmlElement("w:u")
```

Creates or updates a variable that the next lines will use.

### Line 515

```python
    underline.set(qn("w:val"), "single")
```

Runs one normal Python instruction as part of the app.

### Line 516

```python
    run_properties.append(color)
```

Runs one normal Python instruction as part of the app.

### Line 517

```python
    run_properties.append(underline)
```

Runs one normal Python instruction as part of the app.

### Line 518

```python
    run.append(run_properties)
```

Runs one normal Python instruction as part of the app.

### Line 519

```python
    text_node = OxmlElement("w:t")
```

Creates or updates a variable that the next lines will use.

### Line 520

```python
    text_node.text = text
```

Creates or updates a variable that the next lines will use.

### Line 521

```python
    run.append(text_node)
```

Runs one normal Python instruction as part of the app.

### Line 522

```python
    hyperlink.append(run)
```

Runs one normal Python instruction as part of the app.

### Line 523

```python
    paragraph._p.append(hyperlink)
```

Runs one normal Python instruction as part of the app.

### Line 524

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 525

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 526

```python
def create_docx_bytes(report: Dict[str, Any]) -> bytes:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 527

```python
    """Generate an editable Word document and return it as bytes."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 528

```python
    document = Document()
```

Creates a new editable Word document in memory.

### Line 529

```python
    section = document.sections[0]
```

Creates or updates a variable that the next lines will use.

### Line 530

```python
    section.top_margin = Inches(0.55)
```

Creates or updates a variable that the next lines will use.

### Line 531

```python
    section.bottom_margin = Inches(0.55)
```

Creates or updates a variable that the next lines will use.

### Line 532

```python
    section.left_margin = Inches(0.65)
```

Creates or updates a variable that the next lines will use.

### Line 533

```python
    section.right_margin = Inches(0.65)
```

Creates or updates a variable that the next lines will use.

### Line 534

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 535

```python
    brand = document.add_paragraph()
```

Creates or updates a variable that the next lines will use.

### Line 536

```python
    brand.alignment = WD_ALIGN_PARAGRAPH.CENTER
```

Creates or updates a variable that the next lines will use.

### Line 537

```python
    brand_run = brand.add_run("INFINITE")
```

Creates or updates a variable that the next lines will use.

### Line 538

```python
    brand_run.bold = True
```

Creates or updates a variable that the next lines will use.

### Line 539

```python
    brand_run.font.size = Pt(24)
```

Creates or updates a variable that the next lines will use.

### Line 540

```python
    brand_run.font.color.rgb = RGBColor(236, 24, 148)
```

Creates or updates a variable that the next lines will use.

### Line 541

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 542

```python
    managed = document.add_paragraph("Managed by MEDELITE")
```

Creates or updates a variable that the next lines will use.

### Line 543

```python
    managed.alignment = WD_ALIGN_PARAGRAPH.CENTER
```

Creates or updates a variable that the next lines will use.

### Line 544

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 545

```python
    title = document.add_paragraph()
```

Creates or updates a variable that the next lines will use.

### Line 546

```python
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
```

Creates or updates a variable that the next lines will use.

### Line 547

```python
    title_run = title.add_run("FACILITY ASSESSMENT SNAPSHOT")
```

Creates or updates a variable that the next lines will use.

### Line 548

```python
    title_run.bold = True
```

Creates or updates a variable that the next lines will use.

### Line 549

```python
    title_run.font.size = Pt(14)
```

Creates or updates a variable that the next lines will use.

### Line 550

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 551

```python
    state_para = document.add_paragraph(report["state"])
```

Creates or updates a variable that the next lines will use.

### Line 552

```python
    state_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
```

Creates or updates a variable that the next lines will use.

### Line 553

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 554

```python
    table = document.add_table(rows=0, cols=2)
```

Creates or updates a variable that the next lines will use.

### Line 555

```python
    table.style = "Table Grid"
```

Creates or updates a variable that the next lines will use.

### Line 556

```python
    for label, value in report["rows"]:
```

Starts a loop so the app can repeat the same action for several items.

### Line 557

```python
        cells = table.add_row().cells
```

Creates or updates a variable that the next lines will use.

### Line 558

```python
        label_run = cells[0].paragraphs[0].add_run(label)
```

Creates or updates a variable that the next lines will use.

### Line 559

```python
        label_run.bold = True
```

Creates or updates a variable that the next lines will use.

### Line 560

```python
        cells[1].text = str(value)
```

Creates or updates a variable that the next lines will use.

### Line 561

```python
        if label in HOSPITALIZATION_ED_LABELS:
```

Checks a condition so the app can choose the right path.

### Line 562

```python
            shading = OxmlElement("w:shd")
```

Creates or updates a variable that the next lines will use.

### Line 563

```python
            shading.set(qn("w:fill"), "FFF176")
```

Runs one normal Python instruction as part of the app.

### Line 564

```python
            cells[0]._tc.get_or_add_tcPr().append(shading)
```

Runs one normal Python instruction as part of the app.

### Line 565

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 566

```python
    document.add_paragraph()
```

Runs one normal Python instruction as part of the app.

### Line 567

```python
    source = document.add_paragraph("Source: ")
```

Creates or updates a variable that the next lines will use.

### Line 568

```python
    _add_hyperlink(source, f"Official Medicare Care Compare profile for CCN {report['ccn']}", report["source_url"])
```

Runs one normal Python instruction as part of the app.

### Line 569

```python
    generated = document.add_paragraph(f"Generated: {report['generated_at']}")
```

Creates or updates a variable that the next lines will use.

### Line 570

```python
    generated.alignment = WD_ALIGN_PARAGRAPH.CENTER
```

Creates or updates a variable that the next lines will use.

### Line 571

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 572

```python
    buffer = BytesIO()
```

Creates or updates a variable that the next lines will use.

### Line 573

```python
    document.save(buffer)
```

Runs one normal Python instruction as part of the app.

### Line 574

```python
    return buffer.getvalue()
```

Sends the final answer from this function back to the rest of the app.

### Line 575

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 576

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 577

```python
def safe_file_name(report: Dict[str, Any], extension: str) -> str:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 578

```python
    """Create a safe file name for download buttons."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 579

```python
    facility_name = report["rows"][0][1]
```

Creates or updates a variable that the next lines will use.

### Line 580

```python
    clean_name = re.sub(r"[^a-zA-Z0-9]+", "_", facility_name).strip("_")[:60]
```

Creates or updates a variable that the next lines will use.

### Line 581

```python
    return f"{clean_name or 'facility'}_{report['ccn']}_assessment.{extension}"
```

Sends the final answer from this function back to the rest of the app.

### Line 582

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 583

```python

```

Blank line used to separate sections so the code is easier to read.

### Line 584

```python
def build_fake_report() -> Dict[str, Any]:
```

Defines a reusable function so the app can perform this step whenever needed.

### Line 585

```python
    """Build the final report using only fake demo values."""
```

Starts or ends a plain-English Python docstring that explains the purpose of the file or function.

### Line 586

```python
    return build_report(fake_cms_payload(), fake_manual_inputs())
```

Sends the final answer from this function back to the rest of the app.
