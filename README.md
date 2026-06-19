# Medelite Facility Assessment Report Generator - Python Only

This is a Python-only version of the Medelite case study app. It uses Streamlit for the user interface, so there is no custom HTML, CSS, or JavaScript. The user enters a facility CCN, adds Medelite manual inputs, reviews the dashboard, and downloads a PDF or editable Word document.

## Why this is the easiest architecture to explain

The app is split into two Python files:

1. `app.py` - the easy user interface.
2. `report_core.py` - the report engine that fetches data, maps fields, builds the report, and exports files.

This is easy to explain in an interview because the app has one clean flow:

1. Get the CCN.
2. Get CMS data or fake demo data.
3. Get Medelite manual inputs.
4. Combine everything into one report object.
5. Display cards, chart, and table.
6. Export the same report to PDF and Word.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Demo mode

Demo mode is on by default. It uses fake data so reviewers can immediately understand the workflow even if CMS is slow or unavailable.

Fake CCN:

```text
999999
```

Fake Medelite manual inputs:

```text
Facility name override: Sample Valley - Medelite Pilot
EMR: PCC
Current census: 154
Type of patient: Long-term & Short-term
Previous coverage from Medelite: Yes
Previous provider performance: About 28 patients/day
Medical coverage: PCP, Optometry, Podiatry
```

## Real CMS mode

Turn off demo mode in the sidebar, enter a real CCN, fill in manual fields, then click Generate Report.

Test CCN from the case brief:

```text
686123
```

## Features included

- Dynamic CCN lookup.
- CMS Provider Data Catalog API query.
- Facility name override.
- Manual Medelite operational fields.
- PDF export.
- Editable Word `.docx` export.
- Medicare Care Compare source link.
- All 12 Hospitalization/ED metric rows.
- Responsive metric cards.
- Facility/state/national benchmark chart.
- Error handling for invalid CCNs, missing CMS data, partial API failures, and empty benchmark data.
- Demo mode for non-technical reviewers.

## File guide

- `app.py` - Streamlit app people use in the browser.
- `report_core.py` - all Python business logic.
- `sample_output/fake_report_preview.md` - fake final output in plain text.
- `sample_output/fake_report.pdf` - fake generated PDF.
- `sample_output/fake_report.docx` - fake generated Word document.
- `FAKE_DATA_WALKTHROUGH.md` - plain-English walkthrough of the fake example.
- `LINE_BY_LINE_EXPLANATION.md` - line-by-line explanation of the Python files.
- `DEPLOYMENT_STEPS_PYTHON.md` - how to deploy and get live URLs.
