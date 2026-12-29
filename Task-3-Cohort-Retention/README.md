
# Customer Cohort Retention Analysis

## Project Overview

Customer Cohort Retention Analysis is a data analytics project that studies customer purchasing behavior and measures how customer retention changes over time.

The project uses the Online Retail II dataset to group customers according to their first recorded purchase month and analyse their repeat purchasing activity.

It includes data cleaning, cohort analysis, retention calculations, business insights, visualizations, an interactive Streamlit dashboard, and an Excel business report.

## Project Objectives

- Analyse customer purchasing patterns.
- Identify monthly customer cohorts.
- Calculate customer retention rates.
- Build a cohort retention matrix.
- Compare retention performance across cohorts.
- Identify important retention patterns.
- Generate business insights through data analysis.
- Present findings through an interactive dashboard.

## Dataset Information

**Dataset:** Online Retail II

**Source:** Public Online Retail II dataset.

**Original files:** `online_retail_II.xlsx`

The dataset contains retail transaction information, including:

- Invoice
- StockCode
- Description
- Quantity
- InvoiceDate
- Price
- Customer ID
- Country

**Important:** Cohorts are defined using each customer's first recorded purchase month, not their registration or signup date.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- OpenPyXL
- VS Code

## Project Structure

```text
Task-3-Cohort-Retention/
│
├── data/
│   ├── raw/
│   │   └── online_retail_II.xlsx
│   │
│   └── processed/
│       ├── cleaned_retail_data.csv
│       ├── cohort_retention_matrix.csv
│       ├── cohort_customer_counts.csv
│       ├── cohort_sizes.csv
│       └── cohort_summary.csv
│
├── src/
│   ├── inspect_dataset.py
│   ├── clean_data.py
│   ├── cohort_analysis.py
│   ├── business_insights.py
│   ├── visualization.py
│   └── generate_report.py
│
├── charts/
│   ├── cohort_retention_heatmap.png
│   ├── retention_trends.png
│   ├── cohort_size_analysis.png
│   └── interactive_cohort_heatmap.html
│
├── reports/
│   ├── data_quality_report.json
│   ├── cohort_analysis_report.json
│   ├── cohort_business_insights.json
│   ├── cohort_business_insights.txt
│   └── Customer_Cohort_Retention_Report.xlsx
│
├── app.py
└── README.md
```

## Project Workflow

### 1. Dataset Inspection
- Loaded both sheets of the Online Retail II dataset.
- Examined dataset dimensions, data types and missing values.
- Identified duplicate records.

### 2. Data Cleaning
- Combined both dataset sheets.
- Removed duplicate records.
- Handled missing values.
- Removed cancelled transactions.
- Removed invalid quantities and prices.
- Converted data into appropriate formats.
- Created a revenue column.

### 3. Cohort Analysis
- Identified each customer's first purchase month.
- Assigned customers to monthly cohorts.
- Calculated cohort age.
- Generated customer retention counts.
- Created the cohort retention percentage matrix.

### 4. Business Insights
- Calculated average retention by cohort age.
- Identified high- and low-performing cohorts.
- Analysed retention declines.
- Generated business observations.

### 5. Data Visualization
- Created a cohort retention heatmap.
- Created retention trend charts.
- Visualized cohort sizes.
- Generated an interactive Plotly heatmap.

### 6. Interactive Dashboard
Developed a Streamlit dashboard with five sections:

1. Retention Overview
2. Cohort Heatmap
3. Retention Trends
4. Business Insights
5. Data Explorer

Dashboard features:
- Key performance indicators.
- Interactive visualizations.
- Cohort and cohort-age filters.
- Retention matrix exploration.
- CSV download functionality.

### 7. Excel Business Report
Generated a multi-sheet Excel workbook containing:
- Retention Matrix
- Cohort Summary
- Cohort Sizes
- Customer Counts
- Average Retention
- Data Quality
- Cohort Performance
- Business Insights
- Retention Metrics

## How to Run the Project

### Step 1: Install dependencies

```bash
pip install pandas numpy matplotlib seaborn plotly streamlit openpyxl
```

### Step 2: Inspect the dataset

```bash
python src/inspect_dataset.py
```

### Step 3: Clean the dataset

```bash
python src/clean_data.py
```

### Step 4: Perform cohort analysis

```bash
python src/cohort_analysis.py
```

### Step 5: Generate visualizations

```bash
python src/visualization.py
```

### Step 6: Generate business insights

```bash
python src/business_insights.py
```

### Step 7: Generate the Excel report

```bash
python src/generate_report.py
```

### Step 8: Launch the dashboard

```bash
streamlit run app.py
```

## Dataset

Dataset: Online Retail II

Source: Kaggle

The raw and processed datasets are not included
in this repository because of their large file sizes.

Download the dataset from Kaggle and place it
inside the data/raw/ folder before running the project.


## Key Deliverables

- Cleaned retail transaction dataset.
- Customer cohort retention matrix.
- Cohort analysis results.
- Retention visualization charts.
- Business insights reports.
- Interactive Streamlit dashboard.
- Excel business report.

## Business Value

This analysis helps businesses understand repeat purchasing patterns, compare customer cohorts and identify periods where retention declines.

These findings can support customer engagement planning and retention strategy development.

## Limitations

- Cohorts are based on first purchase month rather than signup date.
- Retention measures repeat purchasing activity.
- The analysis identifies patterns and does not establish the causes of customer behavior.
- Recent cohorts have fewer observed follow-up months.

## Author

Data Analytics Internship Project

**Project:** Customer Cohort Retention Analysis

