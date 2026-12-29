
from pathlib import Path
import json
import pandas as pd
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter


# --------------------------------------------------
# PATH CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data" / "processed"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# LOAD DATASETS
# --------------------------------------------------

print("Loading project datasets...")

retention = pd.read_csv(
    DATA_DIR / "cohort_retention_matrix.csv",
    index_col=0
)

cohort_summary = pd.read_csv(
    DATA_DIR / "cohort_summary.csv"
)

cohort_sizes = pd.read_csv(
    DATA_DIR / "cohort_sizes.csv"
)

customer_counts = pd.read_csv(
    DATA_DIR / "cohort_customer_counts.csv"
)

with open(
    REPORT_DIR / "data_quality_report.json",
    "r",
    encoding="utf-8"
) as file:
    quality_report = json.load(file)

with open(
    REPORT_DIR / "cohort_analysis_report.json",
    "r",
    encoding="utf-8"
) as file:
    cohort_report = json.load(file)

with open(
    REPORT_DIR / "cohort_business_insights.json",
    "r",
    encoding="utf-8"
) as file:
    insights = json.load(file)


# --------------------------------------------------
# PREPARE DATA
# --------------------------------------------------

retention.index.name = "Cohort Month"

average_retention = retention.mean(axis=0)

retention_summary = pd.DataFrame({
    "Cohort Age": [
        f"Month {column}" for column in retention.columns
    ],
    "Average Retention (%)": average_retention.round(2).values
})

insights_summary = pd.DataFrame({
    "Business Observation": insights.get(
        "business_observations", []
    )
})

average_retention_data = pd.DataFrame(
    list(
        insights.get(
            "average_retention_by_month", {}
        ).items()
    ),
    columns=["Cohort Age", "Average Retention (%)"]
)


# --------------------------------------------------
# QUALITY REPORT SHEET
# --------------------------------------------------

quality_df = pd.DataFrame(
    [
        {"Metric": key, "Value": str(value)}
        for key, value in quality_report.items()
        if not isinstance(value, (dict, list))
    ]
)


# --------------------------------------------------
# BUSINESS PERFORMANCE SHEET
# --------------------------------------------------

performance_rows = []

for month, details in insights.get(
    "cohort_performance", {}
).items():

    performance_rows.append({
        "Cohort Age": month,
        "Best Cohort": details["best_cohort"],
        "Best Retention (%)": details["best_retention"],
        "Lowest Cohort": details["lowest_cohort"],
        "Lowest Retention (%)": details["lowest_retention"],
        "Cohorts Compared": details["cohorts_compared"]
    })

performance_df = pd.DataFrame(performance_rows)


# --------------------------------------------------
# CREATE EXCEL WORKBOOK
# --------------------------------------------------

output_file = REPORT_DIR / "Customer_Cohort_Retention_Report.xlsx"

with pd.ExcelWriter(
    output_file,
    engine="openpyxl"
) as writer:

    retention.to_excel(
        writer,
        sheet_name="Retention Matrix"
    )

    cohort_summary.to_excel(
        writer,
        sheet_name="Cohort Summary",
        index=False
    )

    cohort_sizes.to_excel(
        writer,
        sheet_name="Cohort Sizes",
        index=False
    )

    customer_counts.to_excel(
        writer,
        sheet_name="Customer Counts"
    )

    retention_summary.to_excel(
        writer,
        sheet_name="Average Retention",
        index=False
    )

    quality_df.to_excel(
        writer,
        sheet_name="Data Quality",
        index=False
    )

    performance_df.to_excel(
        writer,
        sheet_name="Cohort Performance",
        index=False
    )

    insights_summary.to_excel(
        writer,
        sheet_name="Business Insights",
        index=False
    )

    average_retention_data.to_excel(
        writer,
        sheet_name="Retention Metrics",
        index=False
    )


# --------------------------------------------------
# PROFESSIONAL EXCEL FORMATTING
# --------------------------------------------------

workbook = __import__("openpyxl").load_workbook(output_file)

header_fill = PatternFill(
    fill_type="solid",
    fgColor="243B64"
)

header_font = Font(
    bold=True,
    color="FFFFFF",
    size=11
)

for worksheet in workbook.worksheets:

    worksheet.freeze_panes = "A2"

    worksheet.auto_filter.ref = worksheet.dimensions

    for cell in worksheet[1]:

        cell.fill = header_fill
        cell.font = header_font

        cell.alignment = Alignment(
            horizontal="center",
            vertical="center"
        )

    for column_cells in worksheet.columns:

        max_length = 0
        column_letter = get_column_letter(
            column_cells[0].column
        )

        for cell in column_cells:

            if cell.value is not None:
                max_length = max(
                    max_length,
                    len(str(cell.value))
                )

        worksheet.column_dimensions[
            column_letter
        ].width = min(max_length + 4, 45)

    worksheet.sheet_view.showGridLines = False

workbook.save(output_file)


# --------------------------------------------------
# FINAL MESSAGE
# --------------------------------------------------

print("\n" + "=" * 55)
print("EXCEL BUSINESS REPORT GENERATED SUCCESSFULLY")
print("=" * 55)

print("\nWorkbook:", output_file)

print("\nSheets created:")

for sheet in workbook.sheetnames:
    print("-", sheet)

print("\nTask 3 Excel reporting completed!")

