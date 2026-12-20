
from pathlib import Path
import pandas as pd
import json

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "cleaned_marketing_events.csv"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "funnel_summary.csv"
REPORT_FILE = BASE_DIR / "reports" / "funnel_analysis.json"

# Funnel stages
STAGES = [
    "ad_click",
    "landing_page",
    "signup",
    "purchase"
]


def main():
    print("\nMARKETING FUNNEL ANALYSIS")
    print("=" * 45)

    # Load cleaned data
    df = pd.read_csv(INPUT_FILE)

    # Count unique users at every stage
    stage_counts = {}

    for stage in STAGES:
        users = df.loc[df["event"] == stage, "user_id"].nunique()
        stage_counts[stage] = int(users)

    # Calculate conversion and drop-off
    results = []

    for index, stage in enumerate(STAGES):
        users = stage_counts[stage]

        if index == 0:
            previous_users = users
            conversion_rate = 100.0
            drop_off = 0
            drop_off_rate = 0.0
        else:
            previous_stage = STAGES[index - 1]
            previous_users = stage_counts[previous_stage]

            conversion_rate = (
                users / previous_users * 100
                if previous_users > 0 else 0
            )

            drop_off = previous_users - users

            drop_off_rate = (
                drop_off / previous_users * 100
                if previous_users > 0 else 0
            )

        results.append({
            "stage": stage,
            "users": users,
            "previous_stage_users": previous_users,
            "conversion_rate_percent": round(conversion_rate, 2),
            "drop_off_users": drop_off,
            "drop_off_rate_percent": round(drop_off_rate, 2)
        })

    # Create summary DataFrame
    summary = pd.DataFrame(results)

    # Overall conversion rate
    total_users = stage_counts["ad_click"]
    purchases = stage_counts["purchase"]

    overall_conversion = (
        purchases / total_users * 100
        if total_users > 0 else 0
    )

    # Identify biggest drop-off
    drop_off_stages = summary.iloc[1:].copy()

    biggest_drop = drop_off_stages.loc[
        drop_off_stages["drop_off_users"].idxmax()
    ]

    # Save CSV
    summary.to_csv(OUTPUT_FILE, index=False)

    # Save JSON report
    report = {
        "total_users": total_users,
        "purchasing_users": purchases,
        "overall_conversion_rate_percent": round(
            overall_conversion, 2
        ),
        "biggest_drop_off_stage": biggest_drop["stage"],
        "biggest_drop_off_users": int(
            biggest_drop["drop_off_users"]
        ),
        "stage_summary": results
    }

    with open(REPORT_FILE, "w") as file:
        json.dump(report, file, indent=4)

    # Display results
    print("\nFUNNEL SUMMARY")
    print(summary.to_string(index=False))

    print("\nOVERALL CONVERSION RATE:",
          round(overall_conversion, 2), "%")

    print("\nBIGGEST DROP-OFF STAGE:",
          biggest_drop["stage"])

    print("USERS LOST:",
          int(biggest_drop["drop_off_users"]))

    print("\nFiles saved successfully:")
    print(OUTPUT_FILE)
    print(REPORT_FILE)


if __name__ == "__main__":
    main()

