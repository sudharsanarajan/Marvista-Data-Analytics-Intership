Task 1 – Sales Performance Reporting

Internship

Mavrista Technologies – Data Analytics Internship

Project Overview

This project analyses sales transaction data using Python and Pandas. It generates sales summaries, product and salesperson rankings, monthly comparisons, visualisations and an Excel reporting workbook.

Technologies Used

- Python 3.11
- Pandas
- NumPy
- Matplotlib
- OpenPyXL
- VS Code

Dataset

The project uses a sample sales dataset containing 240 records and 8 columns.

The dataset includes:

- Order ID
- Date
- Product
- Quantity
- Unit Price
- Total Sales
- Region
- Salesperson

Project Features

1. Import raw sales data.
2. Inspect and clean the dataset.
3. Calculate sales by product, region and salesperson.
4. Identify the Top 10 products.
5. Identify the Top 5 salespeople.
6. Calculate month-over-month sales growth.
7. Generate a regional bar chart.
8. Generate a monthly sales trend line chart.
9. Create an Excel sales performance report.

Folder Structure

Task-1-Sales-Analysis/
│
├── data/
│   ├── raw/
│   │   └── sales_dataset.csv
│   │
│   └── processed/
│       └── cleaned_sales.csv
│
├── src/
│   ├── inspect_sales.py
│   ├── clean_data.py
│   ├── monthly_analysis.py
│   ├── sales_analysis.py
│   ├── visualization.py
│   └── final_report.py
│
├── charts/
│   ├── region_sales.png
│   └── monthly_sales.png
│
├── reports/
│   └── sales_performance_report.xlsx
│   └── monthly_sales_reports.csv
│   └── product_pivot.csv
│   └── region_pivot.csv
│   └── sales_by_product.csv
│   └── sales_by_region.csv
│   └── sales_by_salesperson.csv
│   └── salesperson_pivot.csv
│   └── top_5_salespeople.csv
│   └── top_10_products.csv
│
└── README.md


How to Run

Activate the virtual environment and run:

python src/inspect_sales.py
python src/clean_data.py
python src/sales_analysis.py
python src/monthly_analysis.py
python src/visualization.py
python src/final_report.py

Output

- Cleaned sales dataset
- Sales summary tables
- Top 10 product ranking
- Top 5 salesperson ranking
- Monthly sales report
- Regional and monthly charts
- Excel sales performance dashboard

Note

The dataset used for this project is a sample dataset for learning and analysis.
