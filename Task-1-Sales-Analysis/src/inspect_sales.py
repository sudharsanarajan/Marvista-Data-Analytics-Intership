
import pandas as pd

# Load the downloaded sales dataset
df = pd.read_csv("data/raw/sales_dataset.csv")

# Display first five records
print("FIRST FIVE RECORDS")
print(df.head())

# Display column names
print("\nCOLUMN NAMES")
print(df.columns.tolist())

# Display dataset size
print("\nDATASET SIZE")
print(df.shape)

# Display data types
print("\nDATA TYPES")
print(df.dtypes)

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Check duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())
