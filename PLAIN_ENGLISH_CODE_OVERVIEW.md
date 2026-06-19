# Plain-English Code Overview

This app has two Python files.

## 1. `app.py` is the screen people use

This file uses Streamlit to make the app easy for non-technical users. Streamlit turns Python commands into a web page with buttons, text boxes, tables, charts, and download buttons.

Important parts:

- `st.title()` shows the Medelite/Infinite title.
- The sidebar gives the user simple instructions.
- The demo toggle lets the user test fake data without needing the CMS website.
- The form collects Medelite-only information like EMR, census, patient type, and previous coverage.
- The Generate Report button tells the app to build the report.
- The metric cards show the most important numbers.
- The chart compares facility values to state and national benchmarks.
- The table shows the exact final report rows.
- The download buttons create the PDF and Word document.

## 2. `report_core.py` is the engine

This file does the real work behind the scenes.

Important parts:

- It stores the CMS dataset IDs.
- It defines the four main hospitalization/ED measures.
- It validates the CCN.
- It calls the CMS API when real mode is used.
- It has fake CMS data for demo mode.
- It maps CMS field names into simple Medelite report names.
- It combines CMS data and manual Medelite inputs into one report object.
- It creates the PDF.
- It creates the Word document.

## The easiest interview explanation

The app is simple because it has one main pipeline:

```text
CCN + Medelite manual inputs
        ↓
CMS data or fake demo data
        ↓
One final report object
        ↓
Dashboard preview + PDF export + Word export
```

That one report object is the most important engineering idea. It means the dashboard, PDF, and Word document all come from the same data, so they stay consistent.
