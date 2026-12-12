
import pandas as pd

# Step 1: Load cleaned dataset
df = pd.read_csv("data/processed/cleaned_sales.csv")

# Step 2: Sales by Product
product_sales = (
    df.groupby("product")["total"]
    .sum()
    .sort_values(ascending=False)
)

# Step 3: Sales by Region
region_sales = (
    df.groupby("region")["total"]
    .sum()
    .sort_values(ascending=False)
)

# Step 4: Sales by Salesperson
salesperson_sales = (
    df.groupby("salesperson")["total"]
    .sum()
    .sort_values(ascending=False)
)

# Step 5: Top 10 Products
top_10_products = product_sales.head(10)

# Step 6: Top 5 Salespeople
top_5_salespeople = salesperson_sales.head(5)

# Step 7: Pivot Table - Sales by Product
product_pivot = pd.pivot_table(
    df,
    values="total",
    index="product",
    aggfunc="sum"
)

# Step 8: Pivot Table - Sales by Region
region_pivot = pd.pivot_table(
    df,
    values="total",
    index="region",
    aggfunc="sum"
)

# Step 9: Pivot Table - Sales by Salesperson
salesperson_pivot = pd.pivot_table(
    df,
    values="total",
    index="salesperson",
    aggfunc="sum"
)

# Step 10: Display results
print("\n========== SALES ANALYSIS ==========")

print("\nTOTAL SALES:")
print(df["total"].sum())

print("\nSALES BY PRODUCT:")
print(product_sales)

print("\nSALES BY REGION:")
print(region_sales)

print("\nSALES BY SALESPERSON:")
print(salesperson_sales)

print("\nTOP 10 PRODUCTS:")
print(top_10_products)

print("\nTOP 5 SALESPEOPLE:")
print(top_5_salespeople)

# Step 11: Save reports
product_sales.to_csv("reports/sales_by_product.csv")
region_sales.to_csv("reports/sales_by_region.csv")
salesperson_sales.to_csv("reports/sales_by_salesperson.csv")

top_10_products.to_csv("reports/top_10_products.csv")
top_5_salespeople.to_csv("reports/top_5_salespeople.csv")

product_pivot.to_csv("reports/product_pivot.csv")
region_pivot.to_csv("reports/region_pivot.csv")
salesperson_pivot.to_csv("reports/salesperson_pivot.csv")

print("\nAll sales analysis reports saved successfully!")

