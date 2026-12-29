
from pathlib import Path
import pandas as pd
import json

# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_FILE = BASE_DIR / "data" / "raw" / "online_retail_II.xlsx"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
REPORT_DIR = BASE_DIR / "reports"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = PROCESSED_DIR / "cleaned_retail_data.csv"
QUALITY_FILE = REPORT_DIR / "data_quality_report.json"

print("=" * 65)
print("       COHORTVISION - ADVANCED DATA CLEANING")
print("=" * 65)

# --------------------------------------------------
# LOAD BOTH EXCEL SHEETS
# --------------------------------------------------

print("\nLoading Excel sheets...")

year_1 = pd.read_excel(
    RAW_FILE,
    sheet_name="Year 2009-2010"
)

year_2 = pd.read_excel(
    RAW_FILE,
    sheet_name="Year 2010-2011"
)

df = pd.concat(
    [year_1, year_2],
    ignore_index=True
)

original_rows = len(df)

print(f"Combined records: {original_rows:,}")

# --------------------------------------------------
# STANDARDIZE COLUMN NAMES
# --------------------------------------------------

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# --------------------------------------------------
# INITIAL DATA QUALITY CHECK
# --------------------------------------------------

initial_missing_customer_ids = int(
    df["customer_id"].isna().sum()
)

initial_duplicates = int(
    df.duplicated().sum()
)

# --------------------------------------------------
# REMOVE EXACT DUPLICATES
# --------------------------------------------------

df = df.drop_duplicates()

# --------------------------------------------------
# CLEAN TEXT COLUMNS
# --------------------------------------------------

for column in ["invoice", "stockcode", "description", "country"]:
    df[column] = df[column].astype("string").str.strip()

# --------------------------------------------------
# CONVERT DATA TYPES
# --------------------------------------------------

df["customer_id"] = pd.to_numeric(
    df["customer_id"],
    errors="coerce"
)

df["quantity"] = pd.to_numeric(
    df["quantity"],
    errors="coerce"
)

df["price"] = pd.to_numeric(
    df["price"],
    errors="coerce"
)

df["invoicedate"] = pd.to_datetime(
    df["invoicedate"],
    errors="coerce"
)

# --------------------------------------------------
# REMOVE INVALID RECORDS
# --------------------------------------------------

before_validation = len(df)

df = df.dropna(
    subset=[
        "invoice",
        "stockcode",
        "invoicedate",
        "customer_id",
        "quantity",
        "price"
    ]
)

missing_required_removed = before_validation - len(df)

# --------------------------------------------------
# IDENTIFY CANCELLED INVOICES
# --------------------------------------------------

cancelled_invoices = int(
    df["invoice"].str.startswith("C", na=False).sum()
)

df = df[
    ~df["invoice"].str.startswith("C", na=False)
].copy()

# --------------------------------------------------
# REMOVE INVALID PURCHASE VALUES
# --------------------------------------------------

invalid_values = (
    (df["quantity"] <= 0) |
    (df["price"] <= 0)
)

invalid_value_rows = int(invalid_values.sum())

df = df[~invalid_values].copy()

# --------------------------------------------------
# CUSTOMER AND REVENUE FEATURES
# --------------------------------------------------

df["customer_id"] = df["customer_id"].astype("int64")

df["revenue"] = df["quantity"] * df["price"]

df["invoice_month"] = (
    df["invoicedate"].dt.to_period("M").astype(str)
)

# --------------------------------------------------
# SORT TRANSACTIONS
# --------------------------------------------------

df = df.sort_values(
    ["customer_id", "invoicedate", "invoice"]
).reset_index(drop=True)

# --------------------------------------------------
# SAVE CLEANED DATA
# --------------------------------------------------

df.to_csv(
    OUTPUT_FILE,
    index=False
)

# --------------------------------------------------
# DATA QUALITY REPORT
# --------------------------------------------------

quality_report = {
    "original_records": int(original_rows),
    "combined_years": [
        "2009-2010",
        "2010-2011"
    ],
    "initial_missing_customer_ids": initial_missing_customer_ids,
    "initial_duplicate_rows": initial_duplicates,
    "missing_required_records_removed": int(missing_required_removed),
    "cancelled_invoice_records_removed": cancelled_invoices,
    "invalid_quantity_or_price_records_removed": invalid_value_rows,
    "final_records": int(len(df)),
    "unique_customers": int(df["customer_id"].nunique()),
    "unique_invoices": int(df["invoice"].nunique()),
    "date_min": str(df["invoicedate"].min()),
    "date_max": str(df["invoicedate"].max()),
    "total_revenue": round(float(df["revenue"].sum()), 2),
    "remaining_missing_values": int(df.isna().sum().sum())
}

with open(QUALITY_FILE, "w", encoding="utf-8") as file:
    json.dump(quality_report, file, indent=4)

# --------------------------------------------------
# FINAL SUMMARY
# --------------------------------------------------

print("\nDATA CLEANING COMPLETED")
print("-" * 65)

for key, value in quality_report.items():
    print(f"{key}: {value}")

print("\nSaved cleaned dataset:")
print(OUTPUT_FILE)

print("\nSaved quality report:")
print(QUALITY_FILE)

print("\nNext stage: Customer Cohort Analysis")

