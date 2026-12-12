
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load cleaned dataset
df = pd.read_csv("data/processed/cleaned_sales.csv")

# Convert date column
df["date"] = pd.to_datetime(df["date"])

# Step 2: Calculate sales by region
region_sales = (
    df.groupby("region")["total"]
    .sum()
    .sort_values(ascending=False)
)

# Step 3: Create regional bar chart
plt.figure(figsize=(9, 5))

region_sales.plot(
    kind="bar",
    title="Total Sales by Region"
)

plt.xlabel("Region")
plt.ylabel("Sales Amount")
plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()

plt.savefig("charts/region_sales.png", dpi=300)
plt.show()

# Step 4: Calculate monthly sales
df["month"] = df["date"].dt.to_period("M")

monthly_sales = (
    df.groupby("month")["total"]
    .sum()
    .sort_index()
)

# Step 5: Create monthly line chart
plt.figure(figsize=(10, 5))

plt.plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o",
    linewidth=2
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales Amount")
plt.xticks(rotation=45)
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()

plt.savefig("charts/monthly_sales.png", dpi=300)
plt.show()

print("Both charts created successfully!")

