
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data" / "processed"
CHART_DIR = BASE_DIR / "charts"

CHART_DIR.mkdir(parents=True, exist_ok=True)

# Input files
FUNNEL_FILE = DATA_DIR / "funnel_summary.csv"
CHANNEL_FILE = DATA_DIR / "channel_analysis.csv"
DEVICE_FILE = DATA_DIR / "device_analysis.csv"

# Chart style
sns.set_theme(style="whitegrid", context="notebook")

STAGE_LABELS = {
    "ad_click": "Ad Click",
    "landing_page": "Landing Page",
    "signup": "Signup",
    "purchase": "Purchase"
}


def create_funnel_chart():

    df = pd.read_csv(FUNNEL_FILE)

    df["stage_label"] = df["stage"].map(STAGE_LABELS)

    # Reverse order for horizontal funnel display
    df = df.iloc[::-1]

    plt.figure(figsize=(10, 6))

    ax = sns.barplot(
        data=df,
        x="users",
        y="stage_label",
        hue="stage_label",
        palette="Blues_r",
        legend=False
    )

    for container in ax.containers:
        ax.bar_label(container, padding=5, fmt="%.0f")

    plt.title(
        "Marketing Conversion Funnel",
        fontsize=16,
        fontweight="bold"
    )
    plt.xlabel("Number of Unique Users")
    plt.ylabel("Funnel Stage")

    plt.tight_layout()

    plt.savefig(
        CHART_DIR / "marketing_funnel.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


def create_channel_chart():

    df = pd.read_csv(CHANNEL_FILE)

    plt.figure(figsize=(10, 6))

    ax = sns.barplot(
        data=df,
        x="channel",
        y="overall_conversion_percent",
        hue="channel",
        palette="viridis",
        legend=False
    )

    for container in ax.containers:
        ax.bar_label(
            container,
            padding=4,
            fmt="%.1f%%"
        )

    plt.title(
        "Conversion Rate by Marketing Channel",
        fontsize=16,
        fontweight="bold"
    )
    plt.xlabel("Marketing Channel")
    plt.ylabel("Overall Conversion Rate (%)")
    plt.xticks(rotation=20)

    plt.tight_layout()

    plt.savefig(
        CHART_DIR / "channel_performance.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


def create_device_chart():

    df = pd.read_csv(DEVICE_FILE)

    plt.figure(figsize=(8, 5))

    ax = sns.barplot(
        data=df,
        x="device",
        y="overall_conversion_percent",
        hue="device",
        palette="Set2",
        legend=False
    )

    for container in ax.containers:
        ax.bar_label(
            container,
            padding=4,
            fmt="%.1f%%"
        )

    plt.title(
        "Conversion Rate by Device",
        fontsize=16,
        fontweight="bold"
    )
    plt.xlabel("Device Type")
    plt.ylabel("Overall Conversion Rate (%)")

    plt.tight_layout()

    plt.savefig(
        CHART_DIR / "device_performance.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


def main():

    print("\nGENERATING MARKETING VISUALISATIONS")
    print("=" * 45)

    create_funnel_chart()
    print("Created: marketing_funnel.png")

    create_channel_chart()
    print("Created: channel_performance.png")

    create_device_chart()
    print("Created: device_performance.png")

    print("\nAll charts generated successfully!")
    print("Chart location:", CHART_DIR)


if __name__ == "__main__":
    main()

