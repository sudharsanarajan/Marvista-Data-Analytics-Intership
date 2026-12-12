
import os
import pandas as pd

from openpyxl import load_workbook
from openpyxl.styles import (
    Font, PatternFill, Alignment, Border, Side
)
from openpyxl.utils import get_column_letter
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.chart.label import DataLabelList

# =====================================================
# 1. LOAD DATA
# =====================================================

df = pd.read_csv("data/processed/cleaned_sales.csv")
df["date"] = pd.to_datetime(df["date"])

os.makedirs("reports", exist_ok=True)

# =====================================================
# 2. BUSINESS METRICS
# =====================================================

total_sales = df["total"].sum()
total_orders = df["order_id"].nunique()
total_quantity = df["quantity"].sum()

average_order_value = (
    total_sales / total_orders if total_orders else 0
)

product_sales = (
    df.groupby("product")["total"]
    .sum()
    .sort_values(ascending=False)
)

region_sales = (
    df.groupby("region")["total"]
    .sum()
    .sort_values(ascending=False)
)

salesperson_sales = (
    df.groupby("salesperson")["total"]
    .sum()
    .sort_values(ascending=False)
)

top_products = product_sales.head(10)
top_salespeople = salesperson_sales.head(5)

df["month"] = df["date"].dt.to_period("M")

monthly_sales = (
    df.groupby("month")["total"]
    .sum()
    .sort_index()
)

mom_growth = monthly_sales.pct_change() * 100

monthly_report = pd.DataFrame({
    "Monthly Sales": monthly_sales,
    "MoM Growth (%)": mom_growth
})

# =====================================================
# 3. CREATE EXCEL WORKBOOK
# =====================================================

output_file = "reports/sales_performance_report.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:

    df.to_excel(writer, sheet_name="Cleaned Data", index=False)

    product_sales.to_frame("Total Sales").to_excel(
        writer, sheet_name="Product Sales"
    )

    region_sales.to_frame("Total Sales").to_excel(
        writer, sheet_name="Region Sales"
    )

    salesperson_sales.to_frame("Total Sales").to_excel(
        writer, sheet_name="Salesperson Sales"
    )

    top_products.to_frame("Total Sales").to_excel(
        writer, sheet_name="Top 10 Products"
    )

    top_salespeople.to_frame("Total Sales").to_excel(
        writer, sheet_name="Top 5 Salespeople"
    )

    monthly_report.to_excel(
        writer, sheet_name="Monthly Analysis"
    )


# =========================================================
# PREMIUM SALES PERFORMANCE DASHBOARD
# =========================================================

wb = load_workbook(output_file)

# Remove old dashboard if it exists
if "Sales Dashboard" in wb.sheetnames:
    del wb["Sales Dashboard"]

ws = wb.create_sheet("Sales Dashboard", 0)
ws.sheet_view.showGridLines = False
ws.sheet_view.zoomScale = 80

# Color palette
NAVY = "101B35"
DARK_BLUE = "17294B"
BLUE = "246BCE"
CYAN = "00C2D1"
TEAL = "00A99D"
PURPLE = "8064D8"
ORANGE = "F39C45"
WHITE = "FFFFFF"
GREY = "A9B7CE"
CARD = "1B2B49"
LIGHT = "EAF0FA"
GREEN = "35C98A"
RED = "FF6577"

CURRENCY = '₹#,##0.00'

# ---------------------------------------------------------
# DASHBOARD BACKGROUND
# ---------------------------------------------------------

for row in range(1, 45):
    ws.row_dimensions[row].height = 25

for col in range(1, 15):
    ws.column_dimensions[get_column_letter(col)].width = 14

for row in ws.iter_rows(min_row=1, max_row=44,
                        min_col=1, max_col=14):
    for cell in row:
        cell.fill = PatternFill("solid", fgColor=NAVY)

# ---------------------------------------------------------
# MAIN HEADER
# ---------------------------------------------------------

ws.merge_cells("A1:N2")
ws["A1"] = "✦  SALES PERFORMANCE"
ws["A1"].font = Font(
    name="Aptos Display",
    size=25,
    bold=True,
    color=WHITE
)
ws["A1"].fill = PatternFill("solid", fgColor=DARK_BLUE)
ws["A1"].alignment = Alignment(
    horizontal="left",
    vertical="center",
    indent=1
)

ws.merge_cells("A3:N3")
ws["A3"] = (
    "BUSINESS INTELLIGENCE  |  REVENUE ANALYTICS  "
    "|  SALES OVERVIEW"
)
ws["A3"].font = Font(
    name="Aptos",
    size=10,
    color=CYAN,
    bold=True
)
ws["A3"].alignment = Alignment(
    horizontal="left",
    indent=2
)

# ---------------------------------------------------------
# KPI CARD FUNCTION
# ---------------------------------------------------------

def create_card(label, value, start_col, end_col,
                accent, number_format=None):

    # Label
    ws.merge_cells(
        start_row=5,
        start_column=start_col,
        end_row=5,
        end_column=end_col
    )

    # Value
    ws.merge_cells(
        start_row=6,
        start_column=start_col,
        end_row=8,
        end_column=end_col
    )

    # Apply background to entire card
    for r in range(5, 9):
        for c in range(start_col, end_col + 1):
            cell = ws.cell(r, c)
            cell.fill = PatternFill("solid", fgColor=CARD)

    label_cell = ws.cell(5, start_col)
    value_cell = ws.cell(6, start_col)

    label_cell.value = label.upper()
    value_cell.value = value

    label_cell.font = Font(
        name="Aptos",
        size=10,
        bold=True,
        color=accent
    )

    value_cell.font = Font(
        name="Aptos Display",
        size=21,
        bold=True,
        color=WHITE
    )

    label_cell.alignment = Alignment(
        horizontal="center",
        vertical="center"
    )

    value_cell.alignment = Alignment(
        horizontal="center",
        vertical="center",
        shrink_to_fit=True
    )

    if number_format:
        value_cell.number_format = number_format

    # Accent borders
    for c in range(start_col, end_col + 1):
        ws.cell(5, c).border = Border(
            top=Side(style="medium", color=accent)
        )

# ---------------------------------------------------------
# KPI CARDS
# ---------------------------------------------------------

create_card(
    "Total Revenue",
    total_sales,
    1, 3,
    CYAN,
    CURRENCY
)

create_card(
    "Total Orders",
    total_orders,
    4, 6,
    PURPLE,
    "#,##0"
)

create_card(
    "Units Sold",
    total_quantity,
    8, 10,
    GREEN,
    "#,##0"
)

create_card(
    "Average Order Value",
    average_order_value,
    11, 14,
    ORANGE,
    CURRENCY
)

# ---------------------------------------------------------
# PERFORMANCE HIGHLIGHTS
# ---------------------------------------------------------

highlights = [
    ("BEST PRODUCT",
     str(product_sales.index[0]) if len(product_sales) else "N/A",
     CYAN),

    ("BEST REGION",
     str(region_sales.index[0]) if len(region_sales) else "N/A",
     GREEN),

    ("TOP SALESPERSON",
     str(salesperson_sales.index[0])
     if len(salesperson_sales) else "N/A",
     PURPLE)
]

for i, (label, value, accent) in enumerate(highlights):

    start = 1 + i * 4
    end = start + 3

    ws.merge_cells(
        start_row=10,
        start_column=start,
        end_row=10,
        end_column=end
    )

    ws.merge_cells(
        start_row=11,
        start_column=start,
        end_row=12,
        end_column=end
    )

    for r in range(10, 13):
        for c in range(start, end + 1):
            ws.cell(r, c).fill = PatternFill(
                "solid", fgColor=DARK_BLUE
            )

    ws.cell(10, start).value = label
    ws.cell(10, start).font = Font(
        size=9, bold=True, color=accent
    )
    ws.cell(10, start).alignment = Alignment(
        horizontal="center"
    )

    ws.cell(11, start).value = value
    ws.cell(11, start).font = Font(
        size=15, bold=True, color=WHITE
    )
    ws.cell(11, start).alignment = Alignment(
        horizontal="center",
        vertical="center",
        shrink_to_fit=True
    )

# ---------------------------------------------------------
# SECTION HEADING FUNCTION
# ---------------------------------------------------------

def section_title(cell_range, title, accent=CYAN):

    ws.merge_cells(cell_range)

    cell = ws[cell_range.split(":")[0]]
    cell.value = title

    cell.font = Font(
        size=12,
        bold=True,
        color=WHITE
    )

    cell.fill = PatternFill(
        "solid", fgColor=DARK_BLUE
    )

    cell.alignment = Alignment(
        horizontal="left",
        vertical="center",
        indent=1
    )

# ---------------------------------------------------------
# CREATE HIDDEN CHART DATA SHEET
# ---------------------------------------------------------

if "Chart Data" in wb.sheetnames:
    del wb["Chart Data"]

chart_ws = wb.create_sheet("Chart Data")

# Monthly data
chart_ws.append(["Month", "Sales"])

for month, amount in monthly_sales.items():
    chart_ws.append([str(month), float(amount)])

# Regional data
chart_ws["D1"] = "Region"
chart_ws["E1"] = "Sales"

for row, (region, amount) in enumerate(
    region_sales.items(), start=2
):
    chart_ws.cell(row, 4, str(region))
    chart_ws.cell(row, 5, float(amount))

# Product data
chart_ws["G1"] = "Product"
chart_ws["H1"] = "Sales"

for row, (product, amount) in enumerate(
    top_products.items(), start=2
):
    chart_ws.cell(row, 7, str(product))
    chart_ws.cell(row, 8, float(amount))

chart_ws.sheet_state = "hidden"

# ---------------------------------------------------------
# MONTHLY SALES LINE CHART
# ---------------------------------------------------------

section_title("A15:G15", "01  MONTHLY REVENUE TREND")

if len(monthly_sales):

    chart = LineChart()

    chart.title = "Monthly Sales"
    chart.style = 13
    chart.height = 8
    chart.width = 17

    chart.y_axis.title = "Revenue (₹)"
    chart.x_axis.title = "Month"

    data = Reference(
        chart_ws,
        min_col=2,
        min_row=1,
        max_row=chart_ws.max_row
    )

    categories = Reference(
        chart_ws,
        min_col=1,
        min_row=2,
        max_row=chart_ws.max_row
    )

    chart.add_data(data, titles_from_data=True)
    chart.set_categories(categories)

    chart.series[0].graphicalProperties.line.solidFill = CYAN
    chart.series[0].graphicalProperties.line.width = 30000
    chart.series[0].marker.symbol = "circle"
    chart.series[0].marker.size = 7
    chart.series[0].marker.graphicalProperties.solidFill = CYAN

    chart.legend = None

    ws.add_chart(chart, "A16")


# ---------------------------------------------------------
# REGIONAL SALES BAR CHART
# ---------------------------------------------------------

section_title("H15:N15", "02  REGIONAL PERFORMANCE", GREEN)

if len(region_sales):

    chart = BarChart()

    chart.type = "bar"
    chart.style = 10
    chart.title = "Sales by Region"
    chart.height = 9
    chart.width = 18

    chart.x_axis.title = "Revenue (₹)"
    chart.y_axis.title = "Region"

    data = Reference(
        chart_ws,
        min_col=5,
        min_row=1,
        max_row=1 + len(region_sales)
    )

    categories = Reference(
        chart_ws,
        min_col=4,
        min_row=2,
        max_row=1 + len(region_sales)
    )

    chart.add_data(data, titles_from_data=True)
    chart.set_categories(categories)

    # Show region names clearly
    chart.y_axis.tickLblPos = "nextTo"
    chart.y_axis.delete = False
    chart.y_axis.scaling.orientation = "maxMin"


    chart.series[0].graphicalProperties.solidFill = GREEN

    chart.legend = None

    ws.add_chart(chart, "H16")


# ---------------------------------------------------------
# TOP 10 PRODUCTS CHART
# ---------------------------------------------------------

section_title("A31:G31", "03  TOP 10 PRODUCT PERFORMANCE", PURPLE)

if len(top_products):

    chart = BarChart()

    chart.type = "bar"
    chart.style = 12
    chart.title = "Top 10 Products by Revenue"
    chart.height = 10
    chart.width = 19

    chart.x_axis.title = "Revenue (₹)"
    chart.y_axis.title = "Product Name"

    data = Reference(
        chart_ws,
        min_col=8,
        min_row=1,
        max_row=1 + len(top_products)
    )

    categories = Reference(
        chart_ws,
        min_col=7,
        min_row=2,
        max_row=1 + len(top_products)
    )

    chart.add_data(data, titles_from_data=True)
    chart.set_categories(categories)

    # Show actual product names
    chart.y_axis.tickLblPos = "nextTo"
    chart.y_axis.delete = False
    chart.y_axis.scaling.orientation = "maxMin"


    chart.series[0].graphicalProperties.solidFill = PURPLE

    chart.legend = None

    ws.add_chart(chart, "A32")


# ---------------------------------------------------------
# TOP SALESPERSON TABLE
# ---------------------------------------------------------

section_title("H31:N31", "04  TOP SALESPEOPLE", ORANGE)

headers = ["RANK", "SALESPERSON", "TOTAL SALES"]

for col, heading in zip([8, 10, 13], headers):

    ws.merge_cells(
        start_row=32,
        start_column=col,
        end_row=32,
        end_column=col + (1 if col == 10 else 0)
    )

    cell = ws.cell(32, col)
    cell.value = heading
    cell.font = Font(
        bold=True,
        size=9,
        color=CYAN
    )
    cell.fill = PatternFill(
        "solid", fgColor=DARK_BLUE
    )

for rank, (person, amount) in enumerate(
    top_salespeople.items(), start=1
):

    row = 32 + rank

    ws.cell(row, 8, rank)
    ws.merge_cells(
        start_row=row,
        start_column=10,
        end_row=row,
        end_column=11
    )
    ws.cell(row, 10, str(person))
    ws.cell(row, 13, float(amount))

    for col in range(8, 15):
        ws.cell(row, col).fill = PatternFill(
            "solid", fgColor=CARD
        )

    ws.cell(row, 8).font = Font(
        bold=True, color=ORANGE
    )

    ws.cell(row, 10).font = Font(
        color=WHITE, size=10
    )

    ws.cell(row, 13).font = Font(
        bold=True, color=GREEN
    )

    ws.cell(row, 13).number_format = CURRENCY

    ws.cell(row, 8).alignment = Alignment(
        horizontal="center"
    )

# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------

ws.merge_cells("A42:N42")

ws["A42"] = "SALES ANALYTICS  |  EXECUTIVE BUSINESS REPORT"

ws["A42"].font = Font(
    size=9,
    italic=True,
    color=GREY
)

ws["A42"].alignment = Alignment(
    horizontal="center"
)

# ---------------------------------------------------------
# FINAL PAGE SETTINGS
# ---------------------------------------------------------

ws.freeze_panes = "A4"

ws.sheet_properties.pageSetUpPr.fitToPage = True
ws.page_setup.orientation = "landscape"
ws.page_setup.paperSize = ws.PAPERSIZE_A3
ws.page_setup.fitToWidth = 1
ws.page_setup.fitToHeight = 1

ws.print_area = "A1:N42"

# Tab colors
ws.sheet_properties.tabColor = CYAN

for sheet in wb.worksheets:
    if sheet.title != "Sales Dashboard":
        sheet.sheet_properties.tabColor = BLUE

# Hide chart data from normal workbook navigation
chart_ws.sheet_state = "hidden"

# Save
wb.save(output_file)

print("PREMIUM SALES DASHBOARD CREATED!")
print("File:", output_file)
print(f"Total Revenue: ₹{total_sales:,.2f}")

