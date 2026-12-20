
from pathlib import Path
import json
import pandas as pd

from openpyxl import load_workbook
from openpyxl.styles import (
    Font, PatternFill, Border, Side, Alignment
)
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter

# ==========================================
# PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
REPORT_DIR = BASE_DIR / "reports"

OUTPUT_FILE = REPORT_DIR / "Marketing_Funnel_Business_Report.xlsx"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

# ==========================================
# INPUT FILES
# ==========================================

funnel = pd.read_csv(DATA_DIR / "funnel_summary.csv")
channels = pd.read_csv(DATA_DIR / "channel_analysis.csv")
devices = pd.read_csv(DATA_DIR / "device_analysis.csv")

with open(REPORT_DIR / "data_quality_report.json", encoding="utf-8") as f:
    quality = json.load(f)

with open(REPORT_DIR / "business_insights.json", encoding="utf-8") as f:
    insights = json.load(f)

# ==========================================
# EXECUTIVE SUMMARY
# ==========================================

total_users = int(insights["total_users"])
purchasers = int(insights["purchasing_users"])
conversion = float(insights["overall_conversion_rate_percent"])

summary = pd.DataFrame([
    ["Metric", "Result"],
    ["Total Users", total_users],
    ["Purchasing Users", purchasers],
    ["Overall Conversion Rate (%)", conversion],
    ["Biggest Drop-off Stage", insights["biggest_drop_off_stage"]],
    ["Best Marketing Channel", insights["best_channel"]],
    ["Lowest Converting Channel", insights["lowest_channel"]],
    ["Best Performing Device", insights["best_device"]],
    ["Dataset Type", "Synthetic Marketing Event Data"]
])

# ==========================================
# DATA QUALITY SUMMARY
# ==========================================

quality_df = pd.DataFrame(
    list(quality.items()),
    columns=["Data Quality Metric", "Value"]
)

# ==========================================
# BUSINESS INSIGHTS
# ==========================================

insight_rows = []

for item in insights["insights"]:
    insight_rows.append(["Business Insight", item])

for item in insights["recommendations"]:
    insight_rows.append(["Recommendation", item])

insight_df = pd.DataFrame(
    insight_rows,
    columns=["Category", "Description"]
)

# ==========================================
# CREATE EXCEL WORKBOOK
# ==========================================

with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:

    summary.iloc[1:].to_excel(
        writer,
        sheet_name="Executive Summary",
        index=False,
        header=False,
        startrow=2
    )

    funnel.to_excel(
        writer,
        sheet_name="Funnel Analysis",
        index=False
    )

    channels.to_excel(
        writer,
        sheet_name="Channel Analysis",
        index=False
    )

    devices.to_excel(
        writer,
        sheet_name="Device Analysis",
        index=False
    )

    quality_df.to_excel(
        writer,
        sheet_name="Data Quality",
        index=False
    )

    insight_df.to_excel(
        writer,
        sheet_name="Business Insights",
        index=False
    )

# ==========================================
# PROFESSIONAL EXCEL FORMATTING
# ==========================================

workbook = load_workbook(OUTPUT_FILE)

dark_blue = "172554"
header_blue = "2563EB"
light_blue = "DBEAFE"
white = "FFFFFF"
border_color = "D1D5DB"

thin_border = Border(
    left=Side(style="thin", color=border_color),
    right=Side(style="thin", color=border_color),
    top=Side(style="thin", color=border_color),
    bottom=Side(style="thin", color=border_color)
)

for ws in workbook.worksheets:

    ws.freeze_panes = "A2"
    ws.sheet_view.showGridLines = False

    # Format column headers
    if ws.title != "Executive Summary":

        for cell in ws[1]:
            cell.fill = PatternFill(
                "solid",
                fgColor=header_blue
            )
            cell.font = Font(
                bold=True,
                color=white,
                size=11
            )
            cell.alignment = Alignment(
                horizontal="center",
                vertical="center",
                wrap_text=True
            )
            cell.border = thin_border

        ws.row_dimensions[1].height = 32

    # Format data cells
    for row in ws.iter_rows():

        for cell in row:

            cell.border = thin_border
            cell.alignment = Alignment(
                vertical="center",
                wrap_text=True
            )

            if cell.row > 1:
                cell.font = Font(
                    name="Aptos",
                    size=10,
                    color="1F2937"
                )

    # Adjust column widths
    for column in ws.columns:

        max_length = 0
        column_letter = get_column_letter(
            column[0].column
        )

        for cell in column:

            if cell.value is not None:
                max_length = max(
                    max_length,
                    len(str(cell.value))
                )

        ws.column_dimensions[column_letter].width = min(
            max(max_length + 4, 16),
            65
        )

# ==========================================
# EXECUTIVE SUMMARY SPECIAL FORMATTING
# ==========================================

ws = workbook["Executive Summary"]

ws.merge_cells("A1:B1")
ws["A1"] = "MARKETING FUNNEL INTELLIGENCE"
ws["A1"].fill = PatternFill("solid", fgColor=dark_blue)
ws["A1"].font = Font(
    bold=True,
    color=white,
    size=18
)
ws["A1"].alignment = Alignment(
    horizontal="center",
    vertical="center"
)

ws.row_dimensions[1].height = 42

ws["A2"] = "Metric"
ws["B2"] = "Result"

for cell in ws[2]:
    cell.fill = PatternFill("solid", fgColor=header_blue)
    cell.font = Font(bold=True, color=white, size=11)
    cell.alignment = Alignment(horizontal="center")

for row in range(3, ws.max_row + 1):

    ws.cell(row, 1).font = Font(
        bold=True,
        color=dark_blue
    )

    ws.cell(row, 1).fill = PatternFill(
        "solid",
        fgColor=light_blue
    )

    ws.cell(row, 2).alignment = Alignment(
        horizontal="left",
        vertical="center"
    )

ws.column_dimensions["A"].width = 36
ws.column_dimensions["B"].width = 38

# ==========================================
# ADD FUNNEL EXCEL CHART
# ==========================================

ws = workbook["Funnel Analysis"]

chart = BarChart()
chart.type = "bar"
chart.style = 10
chart.title = "Marketing Funnel - User Distribution"
chart.x_axis.title = "Number of Users"
chart.y_axis.title = "Funnel Stage"
chart.height = 8
chart.width = 15

data = Reference(
    ws,
    min_col=2,
    min_row=1,
    max_row=ws.max_row
)

categories = Reference(
    ws,
    min_col=1,
    min_row=2,
    max_row=ws.max_row
)

chart.add_data(data, titles_from_data=True)
chart.set_categories(categories)

ws.add_chart(chart, "H2")

# ==========================================
# ADD CHANNEL EXCEL CHART
# ==========================================

ws = workbook["Channel Analysis"]

conversion_column = None

for cell in ws[1]:

    if cell.value == "overall_conversion_percent":
        conversion_column = cell.column
        break

if conversion_column:

    chart = BarChart()
    chart.type = "col"
    chart.style = 11
    chart.title = "Conversion Rate by Channel"
    chart.y_axis.title = "Conversion Rate (%)"
    chart.x_axis.title = "Marketing Channel"
    chart.height = 8
    chart.width = 15

    data = Reference(
        ws,
        min_col=conversion_column,
        min_row=1,
        max_row=ws.max_row
    )

    categories = Reference(
        ws,
        min_col=1,
        min_row=2,
        max_row=ws.max_row
    )

    chart.add_data(data, titles_from_data=True)
    chart.set_categories(categories)

    ws.add_chart(chart, "H2")

# ==========================================
# FINAL SAVE
# ==========================================

workbook.save(OUTPUT_FILE)

print("\n" + "=" * 55)
print("MARKETING FUNNEL BUSINESS REPORT")
print("=" * 55)

print("\nExcel report generated successfully!")

print("\nWorkbook contains:")
for sheet in workbook.sheetnames:
    print(" -", sheet)

print("\nSaved location:")
print(OUTPUT_FILE)

print("\nREPORT GENERATION COMPLETED!")

