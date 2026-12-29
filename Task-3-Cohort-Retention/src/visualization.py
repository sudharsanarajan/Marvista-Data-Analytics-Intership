
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px


# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data" / "processed"
CHART_DIR = BASE_DIR / "charts"

CHART_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# DESIGN CONFIGURATION
# --------------------------------------------------

sns.set_theme(
    style="whitegrid",
    context="notebook",
    font_scale=1.0
)

plt.rcParams["figure.figsize"] = (14, 8)
plt.rcParams["axes.titleweight"] = "bold"
plt.rcParams["axes.titlesize"] = 17


# --------------------------------------------------
# LOAD ANALYSIS RESULTS
# --------------------------------------------------

print("=" * 65)
print("       COHORTVISION - VISUAL ANALYTICS")
print("=" * 65)

retention = pd.read_csv(
    DATA_DIR / "cohort_retention_matrix.csv",
    index_col=0
)

cohort_summary = pd.read_csv(
    DATA_DIR / "cohort_summary.csv"
)

# Convert Month columns into a consistent order
retention.columns = [
    int(column.replace("Month ", ""))
    for column in retention.columns
]

retention = retention.reindex(
    sorted(retention.columns),
    axis=1
)

retention = retention.apply(
    pd.to_numeric,
    errors="coerce"
)


# --------------------------------------------------
# CHART 1 - RETENTION HEATMAP
# --------------------------------------------------

print("\nCreating cohort retention heatmap...")

heatmap_data = retention.copy()

heatmap_data.columns = [
    f"Month {column}"
    for column in heatmap_data.columns
]

fig, ax = plt.subplots(figsize=(17, 10))

sns.heatmap(
    heatmap_data,
    annot=True,
    fmt=".1f",
    cmap="YlGnBu",
    linewidths=0.5,
    linecolor="white",
    mask=heatmap_data.isna(),
    cbar_kws={
        "label": "Customer Retention (%)"
    },
    ax=ax
)

ax.set_title(
    "Customer Cohort Retention Analysis",
    pad=20
)

ax.set_xlabel("Months Since First Purchase")
ax.set_ylabel("Customer Acquisition Cohort")

plt.xticks(rotation=0)
plt.yticks(rotation=0)

plt.tight_layout()

plt.savefig(
    CHART_DIR / "cohort_retention_heatmap.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# --------------------------------------------------
# CHART 2 - RETENTION TREND ANALYSIS
# --------------------------------------------------

print("Creating retention trend chart...")

trend_data = retention.copy()

fig, ax = plt.subplots(figsize=(15, 8))

for cohort in trend_data.index:
    values = trend_data.loc[cohort].dropna()

    if len(values) > 1:
        ax.plot(
            values.index,
            values.values,
            marker="o",
            linewidth=1.5,
            alpha=0.55,
            label=str(cohort)
        )

ax.set_title(
    "Monthly Customer Retention Trends by Cohort",
    pad=18
)

ax.set_xlabel("Months Since First Purchase")
ax.set_ylabel("Retention Rate (%)")

ax.set_xticks(
    sorted(trend_data.columns)
)

ax.set_ylim(0, 105)

ax.grid(
    True,
    linestyle="--",
    alpha=0.4
)

plt.tight_layout()

plt.savefig(
    CHART_DIR / "retention_trends.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# --------------------------------------------------
# CHART 3 - COHORT SIZE ANALYSIS
# --------------------------------------------------

print("Creating cohort size chart...")

fig, ax = plt.subplots(figsize=(15, 7))

sns.barplot(
    data=cohort_summary,
    x="Cohort",
    y="Cohort Size",
    color="steelblue",
    ax=ax
)

ax.set_title(
    "Customer Acquisition Volume by Cohort",
    pad=18
)

ax.set_xlabel("First Purchase Month")
ax.set_ylabel("Number of Customers")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig(
    CHART_DIR / "cohort_size_analysis.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# --------------------------------------------------
# CHART 4 - INTERACTIVE RETENTION HEATMAP
# --------------------------------------------------

print("Creating interactive retention heatmap...")

interactive_data = retention.copy()

interactive_data.index = interactive_data.index.astype(str)

interactive_data.columns = [
    f"Month {column}"
    for column in interactive_data.columns
]

fig = px.imshow(
    interactive_data,
    text_auto=".1f",
    aspect="auto",
    color_continuous_scale="Viridis",
    labels={
        "x": "Months Since First Purchase",
        "y": "Customer Cohort",
        "color": "Retention (%)"
    },
    title="Interactive Customer Cohort Retention Heatmap"
)

fig.update_layout(
    template="plotly_white",
    height=750
)

fig.write_html(
    CHART_DIR / "interactive_cohort_heatmap.html"
)


# --------------------------------------------------
# COMPLETION
# --------------------------------------------------

print("\nVISUALIZATION COMPLETED")
print("-" * 65)

print("\nGenerated charts:")

for file in sorted(CHART_DIR.iterdir()):
    print("-", file.name)

print("\nAll visualizations saved successfully!")

