
from pathlib import Path
import pandas as pd
import json

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
REPORT_DIR = BASE_DIR / "reports"

FUNNEL_FILE = DATA_DIR / "funnel_summary.csv"
CHANNEL_FILE = DATA_DIR / "channel_analysis.csv"
DEVICE_FILE = DATA_DIR / "device_analysis.csv"

TEXT_REPORT = REPORT_DIR / "business_insights.txt"
JSON_REPORT = REPORT_DIR / "business_insights.json"


def main():

    print("\nMARKETING BUSINESS INTELLIGENCE")
    print("=" * 50)

    # Load analysis results
    funnel = pd.read_csv(FUNNEL_FILE)
    channels = pd.read_csv(CHANNEL_FILE)
    devices = pd.read_csv(DEVICE_FILE)

    with open(BASE_DIR / "reports" / "funnel_analysis.json") as file:
        funnel_data = json.load(file)

    # Overall performance
    overall_conversion = funnel_data[
        "overall_conversion_rate_percent"
    ]

    total_users = funnel_data["total_users"]
    purchasers = funnel_data["purchasing_users"]

    # Biggest funnel drop-off
    dropoffs = funnel.iloc[1:].copy()

    biggest_drop = dropoffs.loc[
        dropoffs["drop_off_rate_percent"].idxmax()
    ]

    # Best and lowest converting channels
    best_channel = channels.iloc[
        channels["overall_conversion_percent"].idxmax()
    ]

    worst_channel = channels.iloc[
        channels["overall_conversion_percent"].idxmin()
    ]

    # Best-performing device
    best_device = devices.iloc[
        devices["overall_conversion_percent"].idxmax()
    ]

    # Generate insights
    insights = [
        (
            f"The overall purchase conversion rate is "
            f"{overall_conversion:.2f}%."
        ),
        (
            f"{purchasers} out of {total_users} users "
            f"completed a purchase."
        ),
        (
            f"The largest percentage drop-off occurs after "
            f"the {biggest_drop['stage']} stage, with "
            f"{biggest_drop['drop_off_rate_percent']:.2f}% "
            f"of users lost from the previous stage."
        ),
        (
            f"{best_channel['channel']} is the highest-converting "
            f"channel at "
            f"{best_channel['overall_conversion_percent']:.2f}%."
        ),
        (
            f"{worst_channel['channel']} is the lowest-converting "
            f"channel at "
            f"{worst_channel['overall_conversion_percent']:.2f}%."
        ),
        (
            f"{best_device['device']} has the highest device "
            f"conversion rate at "
            f"{best_device['overall_conversion_percent']:.2f}%."
        )
    ]

    # Business recommendations
    recommendations = [
        (
            f"Investigate the {biggest_drop['stage']} stage. "
            "Review page usability, content clarity and the "
            "next-step experience to understand why users leave."
        ),
        (
            f"Study the campaign strategy used by "
            f"{best_channel['channel']} and test whether its "
            "successful practices can be applied to other channels."
        ),
        (
            f"Review the campaigns from {worst_channel['channel']}. "
            "Check audience targeting, campaign messaging and "
            "landing-page relevance before changing the budget."
        ),
        (
            f"Evaluate the user experience on {best_device['device']} "
            "and compare it with other devices to identify "
            "potential usability improvements."
        )
    ]

    # Build report
    report = []
    report.append("MARKETING FUNNEL INTELLIGENCE")
    report.append("=" * 55)

    report.append("\nKEY PERFORMANCE INDICATORS")
    report.append("-" * 55)
    report.append(f"Total users: {total_users}")
    report.append(f"Purchasing users: {purchasers}")
    report.append(
        f"Overall conversion rate: {overall_conversion:.2f}%"
    )

    report.append("\nAUTOMATED BUSINESS INSIGHTS")
    report.append("-" * 55)

    for number, insight in enumerate(insights, start=1):
        report.append(f"{number}. {insight}")

    report.append("\nBUSINESS RECOMMENDATIONS")
    report.append("-" * 55)

    for number, recommendation in enumerate(
        recommendations, start=1
    ):
        report.append(f"{number}. {recommendation}")

    report.append("\nDATA NOTE")
    report.append("-" * 55)
    report.append(
        "This analysis uses a synthetic dataset. "
        "The results demonstrate an analytical workflow "
        "and should not be interpreted as actual market performance."
    )

    final_text = "\n".join(report)

    # Save text report
    TEXT_REPORT.write_text(final_text, encoding="utf-8")

    # Save structured JSON report
    json_output = {
        "overall_conversion_rate_percent": overall_conversion,
        "total_users": total_users,
        "purchasing_users": purchasers,
        "biggest_drop_off_stage": biggest_drop["stage"],
        "best_channel": best_channel["channel"],
        "lowest_channel": worst_channel["channel"],
        "best_device": best_device["device"],
        "insights": insights,
        "recommendations": recommendations
    }

    with open(JSON_REPORT, "w", encoding="utf-8") as file:
        json.dump(json_output, file, indent=4)

    print(final_text)

    print("\n\nReports saved successfully!")
    print(TEXT_REPORT)
    print(JSON_REPORT)


if __name__ == "__main__":
    main()

