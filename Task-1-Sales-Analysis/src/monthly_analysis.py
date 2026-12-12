
import pandas as pd

# Step 1: Load cleaned dataset
df = pd.read_csv("data/processed/cleaned_sales.csv")

# Step 2: Convert date column
df["date"] = pd.to_datetime(df["date"])

# Step 3: Extract month
df["month"] = df["date"].dt.to_period("M")

# Step 4: Calculate monthly sales
monthly_sales = (
    df.groupby("month")["total"]
    .sum()
    .sort_index()
)

# Step 5: Calculate previous month's sales
previous_sales = monthly_sales.shift(1)

# Step 6: Calculate month-over-month growth
mom_growth = (
    (monthly_sales - previous_sales)
    / previous_sales
) * 100

# Step 7: Create monthly report
monthly_report = pd.DataFrame({
    "Monthly_Sales": monthly_sales,
    "Previous_Month_Sales": previous_sales,
    "MoM_Growth_Percentage": mom_growth
})

# Step 8: Display results
print("\nMONTHLY SALES REPORT")
print("=====================")
print(monthly_report.round(2))

# Step 9: Save report
monthly_report.to_csv(
    "reports/monthly_sales_report.csv"
)

print("\nMonthly sales report saved successfully!")

