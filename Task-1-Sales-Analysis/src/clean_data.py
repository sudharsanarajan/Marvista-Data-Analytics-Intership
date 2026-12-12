
import pandas as pd

# Step 1: Load raw dataset
df = pd.read_csv("data/raw/sales_dataset.csv")

print("BEFORE CLEANING")
print("Rows:", len(df))

# Step 2: Remove duplicate records
df = df.drop_duplicates()

# Step 3: Convert date column into datetime
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Step 4: Remove spaces from text columns
text_columns = ["product", "region", "salesperson"]

for col in text_columns:
    df[col] = df[col].astype("string").str.strip()

# Step 5: Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Step 6: Remove rows with invalid or missing important values
df = df.dropna(
    subset=[
        "order_id",
        "date",
        "product",
        "quantity",
        "unit_price",
        "total",
        "region",
        "salesperson"
    ]
)

# Step 7: Check sales calculation
df["calculated_total"] = (
    df["quantity"] * df["unit_price"]
)

df["total_check"] = (
    df["total"].round(2) ==
    df["calculated_total"].round(2)
)

print("\nINCORRECT SALES CALCULATIONS:")
print((~df["total_check"]).sum())

# Remove temporary columns
df = df.drop(
    columns=["calculated_total", "total_check"]
)

# Step 8: Save cleaned dataset
df.to_csv(
    "data/processed/cleaned_sales.csv",
    index=False
)

print("\nAFTER CLEANING")
print("Rows:", len(df))
print("Columns:", len(df.columns))
print("\nCleaned dataset saved successfully!")

