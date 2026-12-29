
from pathlib import Path
import pandas as pd

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"

print("=" * 65)
print("       COHORTVISION - DATASET INSPECTION")
print("=" * 65)

# Find available dataset files
files = list(RAW_DIR.glob("*.xlsx")) + list(RAW_DIR.glob("*.xls")) + list(RAW_DIR.glob("*.csv"))

if not files:
    raise FileNotFoundError(
        "No Excel or CSV dataset found inside data/raw."
    )

print("\nAvailable dataset files:")

for index, file in enumerate(files, start=1):
    print(f"{index}. {file.name}")

# Use the first available file
file_path = files[0]

print(f"\nSelected file: {file_path.name}")

# Read dataset
if file_path.suffix.lower() in [".xlsx", ".xls"]:
    excel = pd.ExcelFile(file_path)

    print("\nExcel sheet names:")
    for sheet in excel.sheet_names:
        print("-", sheet)

    for sheet in excel.sheet_names:
        df = pd.read_excel(file_path, sheet_name=sheet)

        print("\n" + "=" * 65)
        print(f"SHEET: {sheet}")
        print("=" * 65)

        print("\nDataset shape:")
        print(df.shape)

        print("\nColumn names:")
        print(df.columns.tolist())

        print("\nFirst 5 records:")
        print(df.head())

        print("\nData types:")
        print(df.dtypes)

        print("\nMissing values:")
        print(df.isnull().sum())

        print("\nDuplicate rows:")
        print(df.duplicated().sum())

        print("\nStatistical summary:")
        print(df.describe(include="all").T)

else:
    df = pd.read_csv(file_path)

    print("\nDataset shape:")
    print(df.shape)

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nFirst 5 records:")
    print(df.head())

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate rows:")
    print(df.duplicated().sum())

    print("\nStatistical summary:")
    print(df.describe(include="all").T)

print("\nInspection completed successfully!")

