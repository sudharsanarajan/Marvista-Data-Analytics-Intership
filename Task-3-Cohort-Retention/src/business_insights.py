
from pathlib import Path
import json
import pandas as pd


# --------------------------------------------------
# PATH CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data" / "processed"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# LOAD COHORT RETENTION DATA
# --------------------------------------------------

file_path = DATA_DIR / "cohort_retention_matrix.csv"

if not file_path.exists():
    raise FileNotFoundError(
        "Cohort retention matrix not found. "
        "Run cohort_analysis.py first."
    )

retention = pd.read_csv(file_path, index_col=0)

# Convert column names: Month 0 -> 0, Month 1 -> 1
retention.columns = [
    int(str(column).replace("Month ", ""))
    for column in retention.columns
]

retention = retention.apply(
    pd.to_numeric,
    errors="coerce"
)

retention = retention.reindex(
    sorted(retention.columns),
    axis=1
)


# --------------------------------------------------
# AVERAGE RETENTION BY COHORT AGE
# --------------------------------------------------

average_retention = retention.mean(axis=0)

retention_by_month = {}

for month, value in average_retention.items():

    if pd.notna(value):
        retention_by_month[f"Month {month}"] = round(
            float(value), 2
        )


# --------------------------------------------------
# BEST AND LOWEST PERFORMING COHORTS
# --------------------------------------------------

cohort_performance = {}

for month in [1, 3, 6]:

    if month not in retention.columns:
        continue

    eligible = retention[month].dropna()

    if eligible.empty:
        continue

    best_cohort = eligible.idxmax()
    lowest_cohort = eligible.idxmin()

    cohort_performance[f"Month {month}"] = {
        "best_cohort": str(best_cohort),
        "best_retention": round(
            float(eligible.max()), 2
        ),
        "lowest_cohort": str(lowest_cohort),
        "lowest_retention": round(
            float(eligible.min()), 2
        ),
        "cohorts_compared": int(len(eligible))
    }


# --------------------------------------------------
# RETENTION DROP-OFF ANALYSIS
# --------------------------------------------------

drop_off = {}

for month in range(1, len(retention.columns)):

    previous_month = month - 1

    if previous_month not in retention.columns:
        continue

    previous = retention[previous_month].mean()
    current = retention[month].mean()

    if pd.notna(previous) and pd.notna(current):

        drop_off[f"Month {previous_month} to Month {month}"] = round(
            float(previous - current), 2
        )


# --------------------------------------------------
# IDENTIFY LARGEST RETENTION DROP
# --------------------------------------------------

largest_drop = None

if drop_off:

    largest_period = max(
        drop_off,
        key=drop_off.get
    )

    largest_drop = {
        "period": largest_period,
        "percentage_point_drop": drop_off[largest_period]
    }


# --------------------------------------------------
# GENERATE BUSINESS OBSERVATIONS
# --------------------------------------------------

observations = []

if "Month 1" in retention_by_month:

    observations.append(
        "Average Month 1 retention is "
        f"{retention_by_month['Month 1']}%."
    )

if "Month 3" in retention_by_month:

    observations.append(
        "Average Month 3 retention is "
        f"{retention_by_month['Month 3']}%."
    )

if "Month 6" in retention_by_month:

    observations.append(
        "Average Month 6 retention is "
        f"{retention_by_month['Month 6']}%."
    )

if largest_drop:

    observations.append(
        f"The largest average retention decline occurs during "
        f"{largest_drop['period']}, with a drop of "
        f"{largest_drop['percentage_point_drop']} percentage points."
    )

for month, details in cohort_performance.items():

    observations.append(
        f"{month}: {details['best_cohort']} is the highest-retention "
        f"cohort at {details['best_retention']}%, while "
        f"{details['lowest_cohort']} is the lowest at "
        f"{details['lowest_retention']}%."
    )


# --------------------------------------------------
# SAVE BUSINESS INSIGHTS
# --------------------------------------------------

insights = {
    "analysis_type": "Purchase-Based Customer Cohort Retention",
    "average_retention_by_month": retention_by_month,
    "cohort_performance": cohort_performance,
    "retention_drop_off": drop_off,
    "largest_retention_drop": largest_drop,
    "business_observations": observations
}


json_path = REPORT_DIR / "cohort_business_insights.json"

with open(json_path, "w", encoding="utf-8") as file:
    json.dump(insights, file, indent=4)


# --------------------------------------------------
# SAVE READABLE TEXT REPORT
# --------------------------------------------------

text_path = REPORT_DIR / "cohort_business_insights.txt"

with open(text_path, "w", encoding="utf-8") as file:

    file.write("CUSTOMER COHORT BUSINESS INSIGHTS\n")
    file.write("=" * 45 + "\n\n")

    file.write("AVERAGE RETENTION BY MONTH\n")
    file.write("-" * 35 + "\n")

    for month, value in retention_by_month.items():
        file.write(f"{month}: {value}%\n")

    file.write("\nCOHORT PERFORMANCE\n")
    file.write("-" * 35 + "\n")

    for month, details in cohort_performance.items():

        file.write(f"\n{month}\n")
        file.write(
            f"Best cohort: {details['best_cohort']} "
            f"({details['best_retention']}%)\n"
        )
        file.write(
            f"Lowest cohort: {details['lowest_cohort']} "
            f"({details['lowest_retention']}%)\n"
        )
        file.write(
            f"Cohorts compared: {details['cohorts_compared']}\n"
        )

    file.write("\nRETENTION DROP-OFF\n")
    file.write("-" * 35 + "\n")

    for period, value in drop_off.items():
        file.write(f"{period}: {value} percentage points\n")

    file.write("\nBUSINESS OBSERVATIONS\n")
    file.write("-" * 35 + "\n")

    for number, observation in enumerate(observations, start=1):
        file.write(f"{number}. {observation}\n")


# --------------------------------------------------
# FINAL OUTPUT
# --------------------------------------------------

print("\n" + "=" * 55)
print("CUSTOMER COHORT BUSINESS INSIGHTS GENERATED")
print("=" * 55)

print("\nAVERAGE RETENTION:")

for month, value in retention_by_month.items():
    print(f"{month}: {value}%")

print("\nBUSINESS OBSERVATIONS:")

for observation in observations:
    print("-", observation)

print("\nFiles saved successfully:")
print(json_path)
print(text_path)

print("\nBusiness insights analysis completed!")

