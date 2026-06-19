# 15-Minute Interview Script - Python-Only Version

## 30-second summary

I built this as a Python-only Streamlit app because Streamlit lets me create a simple web interface without writing separate HTML, CSS, or JavaScript. The user either enters a real CMS CCN or uses fake demo data, then fills in the Medelite-only fields. The app combines CMS data and Medelite manual inputs into one report object. That same report object powers the dashboard cards, benchmark chart, report table, PDF export, and Word export. This makes the app easy for non-technical users and easy to explain technically.

## Engineering choices

### Why Python only?

Python keeps the project easier to understand. `app.py` handles the screen, and `report_core.py` handles the logic.

### Why Streamlit?

Streamlit is the simplest Python web app framework for this kind of internal tool. It gives form inputs, charts, tables, and download buttons without needing a frontend framework.

### Why one report object?

One report object keeps everything consistent. The preview, PDF, and Word document all use the same final rows, so the numbers do not drift between outputs.

### Why demo mode?

Demo mode makes the app easy to review even if the CMS API is slow, unavailable, or blocked during a screen share.

### How did I map the 12 metrics?

I mapped four core facility measures: short-term hospitalization, short-stay ED visits, long-term hospitalization, and long-stay ED visits. For each one, the app also adds state and national benchmarks. Four facility measures times three values each equals the 12 required Hospitalization/ED rows.

### How did I handle errors?

The app validates the CCN, shows clear errors when no CMS facility is found, and continues with warnings if optional claims/state/national benchmark data is missing.
