# Deployment Steps for the Python-Only Version

The easiest Python deployment option is Streamlit Community Cloud because this app is a Streamlit app.

## Step 1 - Create a public GitHub repository

1. Go to GitHub.
2. Click New repository.
3. Name it `medelite-python-facility-assessment`.
4. Set it to Public.
5. Upload all files from this folder.
6. Make sure `app.py`, `report_core.py`, and `requirements.txt` are at the top level of the repo.

Your public code URL will look like:

```text
https://github.com/YOUR-GITHUB-USERNAME/medelite-python-facility-assessment
```

## Step 2 - Deploy on Streamlit Community Cloud

1. Go to Streamlit Community Cloud.
2. Sign in with GitHub.
3. Click New app.
4. Pick your repository: `medelite-python-facility-assessment`.
5. Branch: `main`.
6. Main file path: `app.py`.
7. Click Deploy.

Your live app URL will look like:

```text
https://YOUR-APP-NAME.streamlit.app
```

## Step 3 - Test before submission

1. Open the live app URL.
2. Leave demo mode on.
3. Click Generate Report.
4. Confirm the table appears.
5. Confirm the chart appears.
6. Download the PDF.
7. Download the Word document.
8. Turn demo mode off and test CCN `686123`.

## Step 4 - Submit these two links

```text
Live Hosted Application URL:
https://YOUR-APP-NAME.streamlit.app
```

```text
Public Code Repository URL:
https://github.com/YOUR-GITHUB-USERNAME/medelite-python-facility-assessment
```
