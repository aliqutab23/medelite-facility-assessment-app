# Python-Only Feature Audit

| Requirement | Included? | Where |
|---|---:|---|
| Dynamic CCN lookup | Yes | `app.py` asks for CCN; `report_core.py` validates and queries CMS. |
| CMS data engine | Yes | `fetch_cms_payload()` in `report_core.py`. |
| Facility name override | Yes | `ManualInputs.facility_name_override`; used first in `build_report()`. |
| Manual operational inputs | Yes | `get_manual_inputs()` in `app.py`. |
| PDF export | Yes | `create_pdf_bytes()` in `report_core.py`; Streamlit download button in `app.py`. |
| Medicare source hyperlink | Yes | `source_url` in `build_report()`; PDF and Word include source links. |
| Live deployment ready | Yes | `requirements.txt` and `DEPLOYMENT_STEPS_PYTHON.md`. |
| All 12 Hospitalization/ED rows | Yes | `HOSPITALIZATION_ED_LABELS` and `build_report()` in `report_core.py`. |
| Word `.docx` export | Yes | `create_docx_bytes()` in `report_core.py`. |
| Responsive data cards/charts | Yes | `show_metric_cards()` and `show_benchmark_chart()` in `app.py`. |
| Advanced error handling | Yes | CCN validation, try/except around CMS optional lookups, warnings for missing data. |
| High-fidelity design polish | Yes | Streamlit step-by-step flow, metric cards, chart, branded PDF, branded DOCX. |
| Easy non-technical demo | Yes | Demo mode uses fake data by default. |

## 12 Hospitalization/ED rows included

1. Short Term Hospitalization
2. STR National Avg. for Hospitalization
3. STR State National Avg. for Hospitalization
4. STR ED Visit
5. STR ED Visits National Avg.
6. STR ED Visits State Avg.
7. LT Hospitalization
8. LT National Avg. for Hospitalization
9. LT State National Avg. for Hospitalization
10. ED Visit
11. LT ED Visits National Avg.
12. LT ED Visits State Avg.
