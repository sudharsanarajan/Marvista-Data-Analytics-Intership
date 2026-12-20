
from pathlib import Path
import pandas as pd
import json

# --------------------------------------------------
# 1. PATH CONFIGURATION
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parents[1]

RAW_FILE = PROJECT_DIR / "data" / "raw" / "marketing_events.csv"
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"
REPORTS_DIR = PROJECT_DIR / "reports"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
REPORTS_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = PROCESSED_DIR / "cleaned_marketing_events.csv"
QUALITY_REPORT = REPORTS_DIR / "data_quality_report.json"

# --------------------------------------------------
# 2. LOAD RAW DATA
# --------------------------------------------------

df = pd.read_csv(RAW_FILE)

initial_rows = len(df)

print("=" * 55)
print("MARKETING DATA CLEANING AND VALIDATION")
print("=" * 55)

print(f"Original records: {initial_rows:,}")

# --------------------------------------------------
# 3. CHECK REQUIRED COLUMNS
# --------------------------------------------------

required_columns = [
    "event_id",
    "user_id",
    "event",
    "event_timestamp",
    "channel",
    "campaign",
    "device",
    "country"
]

missing_columns = [
    column for column in required_columns
    if column not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Missing required columns: {missing_columns}"
    )

df = df[required_columns].copy()

# --------------------------------------------------
# 4. STANDARDIZE TEXT COLUMNS
# --------------------------------------------------

text_columns = [
    "event_id",
    "user_id",
    "event",
    "channel",
    "campaign",
    "device",
    "country"
]

for column in text_columns:
    df[column] = (
        df[column]
        .astype("string")
        .str.strip()
    )

# Convert empty strings into missing values.
df[text_columns] = df[text_columns].replace(
    "", pd.NA
)

# Standardize event names.
df["event"] = df["event"].str.lower()

# --------------------------------------------------
# 5. REMOVE EXACT DUPLICATE ROWS
# --------------------------------------------------

exact_duplicates = int(df.duplicated().sum())

df = df.drop_duplicates()

# --------------------------------------------------
# 6. REMOVE DUPLICATE EVENT IDS
# --------------------------------------------------

duplicate_event_ids = int(
    df.duplicated(subset=["event_id"], keep="first").sum()
)

df = df.drop_duplicates(
    subset=["event_id"],
    keep="first"
)

# --------------------------------------------------
# 7. VALIDATE REQUIRED VALUES
# --------------------------------------------------

missing_before = int(df[required_columns].isna().sum().sum())

df = df.dropna(
    subset=[
        "event_id",
        "user_id",
        "event",
        "event_timestamp",
        "channel"
    ]
).copy()

# --------------------------------------------------
# 8. VALIDATE EVENT NAMES AND TIMESTAMPS
# --------------------------------------------------

valid_events = {
    "ad_click",
    "landing_page",
    "signup",
    "purchase"
}

invalid_event_count = int(
    (~df["event"].isin(valid_events)).sum()
)

df = df[df["event"].isin(valid_events)].copy()

df["event_timestamp"] = pd.to_datetime(
    df["event_timestamp"],
    errors="coerce"
)

invalid_timestamp_count = int(
    df["event_timestamp"].isna().sum()
)

df = df.dropna(
    subset=["event_timestamp"]
).copy()

# --------------------------------------------------
# 9. REMOVE REPEATED USER-STAGE EVENTS
# --------------------------------------------------

duplicate_user_events = int(
    df.duplicated(
        subset=["user_id", "event"],
        keep="first"
    ).sum()
)

df = df.sort_values(
    ["user_id", "event_timestamp"]
)

df = df.drop_duplicates(
    subset=["user_id", "event"],
    keep="first"
)

# --------------------------------------------------
# 10. VALIDATE USER JOURNEY ORDER
# --------------------------------------------------

event_order = {
    "ad_click": 1,
    "landing_page": 2,
    "signup": 3,
    "purchase": 4
}

df["stage_order"] = df["event"].map(event_order)

# Find users whose events do not follow the expected order.
journey_check = (
    df.groupby("user_id")["stage_order"]
    .agg(list)
)

invalid_journeys = []

for user_id, stages in journey_check.items():
    if stages != sorted(stages):
        invalid_journeys.append(user_id)

invalid_journey_count = len(invalid_journeys)

# Keep only valid journeys for the analysis dataset.
df = df[
    ~df["user_id"].isin(invalid_journeys)
].copy()

df = df.sort_values(
    ["user_id", "event_timestamp"]
)

df = df.drop(columns=["stage_order"])

# --------------------------------------------------
# 11. SAVE CLEANED DATA
# --------------------------------------------------

df.to_csv(
    OUTPUT_FILE,
    index=False
)

# --------------------------------------------------
# 12. GENERATE DATA QUALITY REPORT
# --------------------------------------------------

quality_report = {
    "original_records": int(initial_rows),
    "cleaned_records": int(len(df)),
    "records_removed": int(initial_rows - len(df)),
    "unique_users": int(df["user_id"].nunique()),
    "exact_duplicate_rows": exact_duplicates,
    "duplicate_event_ids": duplicate_event_ids,
    "missing_values_before_required_field_removal": missing_before,
    "invalid_event_names": invalid_event_count,
    "invalid_timestamps": invalid_timestamp_count,
    "duplicate_user_events": duplicate_user_events,
    "invalid_user_journeys": invalid_journey_count,
    "remaining_missing_values": int(df.isna().sum().sum())
}

with open(QUALITY_REPORT, "w", encoding="utf-8") as file:
    json.dump(
        quality_report,
        file,
        indent=4
    )

# --------------------------------------------------
# 13. DISPLAY RESULTS
# --------------------------------------------------

print("\nDATA QUALITY REPORT")
print("-" * 55)

for key, value in quality_report.items():
    print(f"{key.replace('_', ' ').title()}: {value:,}")

print("\nEvent distribution after cleaning:")
print(df["event"].value_counts())

print("\nUnique users after cleaning:")
print(df["user_id"].nunique())

print("\nCleaned dataset saved:")
print(OUTPUT_FILE)

print("\nQuality report saved:")
print(QUALITY_REPORT)

print("\nDATA CLEANING COMPLETED SUCCESSFULLY")
print("=" * 55)

