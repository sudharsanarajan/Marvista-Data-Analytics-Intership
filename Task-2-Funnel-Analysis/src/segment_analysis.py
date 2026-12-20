
from pathlib import Path
import pandas as pd

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    BASE_DIR / "data" / "processed"
    / "cleaned_marketing_events.csv"
)

CHANNEL_OUTPUT = (
    BASE_DIR / "data" / "processed"
    / "channel_analysis.csv"
)

DEVICE_OUTPUT = (
    BASE_DIR / "data" / "processed"
    / "device_analysis.csv"
)


STAGES = [
    "ad_click",
    "landing_page",
    "signup",
    "purchase"
]


def analyze_segment(df, segment_column):
    """Calculate funnel performance for each segment."""

    rows = []

    for segment, group in df.groupby(segment_column):

        stage_users = {
            stage: group.loc[
                group["event"] == stage, "user_id"
            ].nunique()
            for stage in STAGES
        }

        total_users = stage_users["ad_click"]
        purchases = stage_users["purchase"]

        overall_conversion = (
            purchases / total_users * 100
            if total_users > 0 else 0
        )

        rows.append({
            segment_column: segment,
            "total_users": total_users,
            "landing_page_users": stage_users["landing_page"],
            "signup_users": stage_users["signup"],
            "purchasing_users": purchases,
            "overall_conversion_percent": round(
                overall_conversion, 2
            )
        })

    result = pd.DataFrame(rows)

    return result.sort_values(
        "overall_conversion_percent",
        ascending=False
    )


def main():

    print("\nSEGMENT PERFORMANCE ANALYSIS")
    print("=" * 50)

    df = pd.read_csv(INPUT_FILE)

    # Channel-wise analysis
    channel_result = analyze_segment(df, "channel")

    channel_result.to_csv(
        CHANNEL_OUTPUT,
        index=False
    )

    print("\nCHANNEL PERFORMANCE")
    print(channel_result.to_string(index=False))

    # Device-wise analysis
    device_result = analyze_segment(df, "device")

    device_result.to_csv(
        DEVICE_OUTPUT,
        index=False
    )

    print("\nDEVICE PERFORMANCE")
    print(device_result.to_string(index=False))

    # Best-performing segments
    best_channel = channel_result.iloc[0]
    best_device = device_result.iloc[0]

    print("\nBUSINESS INSIGHTS")
    print("-" * 40)

    print(
        "Best channel:",
        best_channel["channel"]
    )

    print(
        "Channel conversion rate:",
        best_channel["overall_conversion_percent"],
        "%"
    )

    print(
        "Best device:",
        best_device["device"]
    )

    print(
        "Device conversion rate:",
        best_device["overall_conversion_percent"],
        "%"
    )

    print("\nAnalysis files saved successfully.")


if __name__ == "__main__":
    main()

