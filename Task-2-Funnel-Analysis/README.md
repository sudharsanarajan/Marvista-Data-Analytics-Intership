Marketing Funnel Intelligence Dashboard

Project Overview

This project analyzes synthetic marketing event data to understand customer behavior, marketing channel performance, and conversion rates.

The objective is to identify customer drop-off points and generate actionable business insights using Python, Pandas, Plotly, and Streamlit.

Project Objectives

- Analyze the customer conversion funnel.
- Measure marketing channel performance.
- Compare conversion rates across devices.
- Identify major customer drop-off stages.
- Generate business insights and recommendations.
- Develop an interactive analytics dashboard.

Technologies Used

- Python 3.11
- Pandas
- NumPy
- Matplotlib
- Plotly
- Streamlit
- Excel / OpenPyXL
- Git and GitHub

Dashboard Features

1. Executive KPI overview
2. Interactive marketing funnel analysis
3. Channel performance comparison
4. Device-wise conversion analysis
5. Automated business insights
6. Interactive data filters
7. Filtered dataset download

Project Structure

Task-2-Marketing-Funnel/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── generate_report.py
│   └── analysis scripts
│
├── reports/
│   ├── Marketing_Funnel_Business_Report.xlsx
│   ├── data_quality_report.json
│   └── business_insights.json
│
├── app.py
├── README.md
└── requirements.txt

How to Run

Install dependencies:

pip install -r requirements.txt

Launch the dashboard:

python -m streamlit run app.py

Generate the Excel report:

python src/generate_report.py

Dataset

This project uses synthetic marketing event data for educational and analytical purposes. It does not represent actual customer or company records.

Expected Business Value

The analysis helps identify conversion weaknesses, compare marketing channels, evaluate device performance, and support data-driven marketing decisions.

Project Status

Completed as part of a Data Analytics Internship project.

Author

Data Analytics Intern
