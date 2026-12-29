
from pathlib import Path
import pandas as pd
import json

# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    BASE_DIR / "data" / "processed"
    / "cleaned_retail_data.csv"
)

PROCESSED_DIR = BASE_DIR / "data" / "processed"
REPORT_DIR = BASE_DIR / "reports"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# LOAD CLEANED DATA
# --------------------------------------------------

print("=" * 65)
print("       COHORTVISION - CUSTOMER COHORT ANALYSIS")
print("=" * 65)

df = pd.read_csv(
    INPUT_FILE,
    parse_dates=["invoicedate"]
)

# --------------------------------------------------
# CREATE PURCHASE MONTH
# --------------------------------------------------

df["purchase_month"] = (
    df["invoicedate"]
    .dt.to_period("M")
)

# --------------------------------------------------
# ASSIGN CUSTOMER COHORT
# --------------------------------------------------

df["cohort_month"] = (
    df.groupby("customer_id")["purchase_month"]
    .transform("min")
)

# --------------------------------------------------
# CALCULATE COHORT INDEX
# --------------------------------------------------

df["cohort_index"] = (
    (df["purchase_month"].dt.year -
     df["cohort_month"].dt.year) * 12
    +
    (df["purchase_month"].dt.month -
     df["cohort_month"].dt.month)
)

# --------------------------------------------------
# CUSTOMER ACTIVITY BY COHORT
# --------------------------------------------------

cohort_data = (
    df.groupby(
        ["cohort_month", "cohort_index"]
    )["customer_id"]
    .nunique()
    .reset_index(name="active_customers")
)

# --------------------------------------------------
# CREATE RETENTION MATRIX
# --------------------------------------------------

retention_counts = cohort_data.pivot(
    index="cohort_month",
    columns="cohort_index",
    values="active_customers"
)

# Ensure the first month is available
retention_counts = retention_counts.sort_index()

cohort_sizes = retention_counts[0]

retention_matrix = retention_counts.divide(
    cohort_sizes,
    axis=0
) * 100

retention_matrix = retention_matrix.round(2)

retention_matrix.index = (
    retention_matrix.index.astype(str)
)

retention_matrix.columns = [
    f"Month {int(column)}"
    for column in retention_matrix.columns
]

# --------------------------------------------------
# SAVE RESULTS
# --------------------------------------------------

retention_matrix.to_csv(
    PROCESSED_DIR / "cohort_retention_matrix.csv"
)

retention_counts.to_csv(
    PROCESSED_DIR / "cohort_customer_counts.csv"
)

cohort_sizes.rename(
    "cohort_size"
).to_csv(
    PROCESSED_DIR / "cohort_sizes.csv"
)

# --------------------------------------------------
# COHORT SUMMARY
# --------------------------------------------------

summary = []

for cohort, row in retention_matrix.iterrows():

    valid_values = row.dropna()

    summary.append({
        "Cohort": cohort,
        "Cohort Size": int(
            cohort_sizes.loc[pd.Period(cohort, freq="M")]
        ),
        "Month 1 Retention (%)": (
            float(row.get("Month 1", 0))
        ),
        "Month 3 Retention (%)": (
            float(row.get("Month 3", 0))
        ),
        "Month 6 Retention (%)": (
            float(row.get("Month 6", 0))
        ),
        "Latest Observed Retention (%)": (
            float(valid_values.iloc[-1])
            if len(valid_values) else 0
        ),
        "Observed Months": int(len(valid_values))
    })

cohort_summary = pd.DataFrame(summary)

cohort_summary.to_csv(
    PROCESSED_DIR / "cohort_summary.csv",
    index=False
)

# --------------------------------------------------
# ANALYSIS REPORT
# --------------------------------------------------

report = {
    "total_customers": int(df["customer_id"].nunique()),
    "total_cohorts": int(retention_matrix.shape[0]),
    "first_cohort": str(retention_matrix.index.min()),
    "last_cohort": str(retention_matrix.index.max()),
    "maximum_cohort_age": int(
        retention_counts.columns.max()
    ),
    "retention_method": (
        "Purchase-based monthly cohort retention"
    ),
    "cohort_definition": (
        "Customer's first recorded purchase month"
    )
}

with open(
    REPORT_DIR / "cohort_analysis_report.json",
    "w",
    encoding="utf-8"
) as file:
    json.dump(report, file, indent=4)

# --------------------------------------------------
# DISPLAY RESULTS
# --------------------------------------------------

print("\nCOHORT ANALYSIS COMPLETED")
print("-" * 65)

print("\nAnalysis Summary:")
for key, value in report.items():
    print(f"{key}: {value}")

print("\nRetention Matrix:")
print(retention_matrix.to_string())

print("\nCohort Summary:")
print(cohort_summary.to_string(index=False))

print("\nGenerated files:")
print("- cohort_retention_matrix.csv")
print("- cohort_customer_counts.csv")
print("- cohort_sizes.csv")
print("- cohort_summary.csv")
print("- cohort_analysis_report.json")

