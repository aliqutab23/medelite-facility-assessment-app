# Fake Data Walkthrough - Plain English

This file shows what Medelite would type, what the fake CMS data looks like, what the app does step by step, and what the final output looks like.

## 1. What the Medelite user types

These are the internal Medelite fields that CMS does not know:

| Medelite input | Fake example value |
|---|---|
| Facility name override | Sample Valley - Medelite Pilot |
| EMR | PCC |
| Current census | 154 |
| Type of patient | Long-term & Short-term |
| Previous coverage from Medelite | Yes |
| Previous provider performance | About 28 patients/day |
| Medical coverage | PCP, Optometry, Podiatry |

Plain English: these are the things a Medelite employee knows internally, but the public government database does not.

## 2. What fake CMS data looks like

The app pretends CMS returned this public facility information:

| CMS field | Fake CMS value |
|---|---|
| CCN | 999999 |
| Provider name | Sample Valley Skilled Nursing and Rehab Center |
| Address | 100 Care Way |
| City | Example City |
| State | NY |
| Certified beds | 180 |
| Overall star rating | 3 |
| Health inspection rating | 2 |
| Staffing rating | 4 |
| Quality of resident care rating | 5 |

The app also pretends CMS returned these hospitalization and emergency department values:

| Metric | Facility | State average | National average |
|---|---:|---:|---:|
| Short-term hospitalization | 17.4% | 20.2% | 21.5% |
| Short-stay ED visits | 10.8% | 12.6% | 11.6% |
| Long-term hospitalization | 1.42 | 1.70 | 1.65 |
| Long-stay ED visits | 4.90 | 5.80 | 5.25 |

## 3. What the app does step by step

1. The app starts in demo mode so a non-technical reviewer can test it immediately.
2. It loads fake CMS-style data instead of calling the internet.
3. It fills the manual Medelite inputs with fake example values.
4. When the user clicks Generate Report, the app sends the fake CMS data and manual inputs into `build_report()`.
5. `build_report()` chooses the facility name override instead of the legal CMS name.
6. It builds the location as `100 Care Way, Example City, NY`.
7. It copies the manual EMR, census, patient type, prior coverage, provider performance, and medical coverage into the report.
8. It copies the CMS star ratings into the report.
9. It maps the four facility hospitalization/ED measures and the eight benchmark values into the 12 required report rows.
10. It creates one final report object.
11. The Streamlit app uses that report object to show metric cards.
12. The Streamlit app uses the same report object to show the benchmark bar chart.
13. The Streamlit app uses the same report object to show the final table.
14. The PDF button turns the same report object into a PDF.
15. The Word button turns the same report object into an editable `.docx` file.

## 4. What the final output looks like

The generated report starts like this:

```text
INFINITE - Managed by MEDELITE
FACILITY ASSESSMENT SNAPSHOT
State: NY
```

Then the table looks like this:

| Field | Value |
|---|---|
| Name of Facility | Sample Valley - Medelite Pilot |
| Location | 100 Care Way, Example City, NY |
| EMR | PCC |
| Census Capacity | 180 |
| Current Census | 154 |
| Type of Patient | Long-term & Short-term |
| Previous Coverage from Medelite | Yes |
| Previous Provider Performance from Medelite | About 28 patients/day |
| Medical Coverage | PCP, Optometry, Podiatry |
| Overall Star Rating | 3 |
| Health Inspection | 2 |
| Staffing | 4 |
| Quality of Resident Care | 5 |
| Short Term Hospitalization | 17.4% |
| STR National Avg. for Hospitalization | 21.5% |
| STR State National Avg. for Hospitalization | 20.2% |
| STR ED Visit | 10.8% |
| STR ED Visits National Avg. | 11.6% |
| STR ED Visits State Avg. | 12.6% |
| LT Hospitalization | 1.42 |
| LT National Avg. for Hospitalization | 1.65 |
| LT State National Avg. for Hospitalization | 1.7 |
| ED Visit | 4.9 |
| LT ED Visits National Avg. | 5.25 |
| LT ED Visits State Avg. | 5.8 |

## 5. Why this is easy for people with little tech knowledge

The user does not need to know coding. They only follow the numbered screen:

1. Choose demo or real CMS lookup.
2. Enter the CCN.
3. Type the Medelite notes.
4. Click Generate Report.
5. Download PDF or Word.

The app hides the technical API and document-generation work behind normal form fields and buttons.
