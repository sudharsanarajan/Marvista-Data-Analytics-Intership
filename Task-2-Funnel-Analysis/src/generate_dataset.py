
from pathlib import Path

import numpy as np
import pandas as pd

# --------------------------------------------------
# 1. PROJECT CONFIGURATION
# --------------------------------------------------

RANDOM_SEED = 42
TOTAL_USERS = 2_000

rng = np.random.default_rng(RANDOM_SEED)

PROJECT_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_DIR / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = RAW_DIR / "marketing_events.csv"

# --------------------------------------------------
# 2. MARKETING CHANNELS AND ATTRIBUTES
# --------------------------------------------------

channels = ["Google Ads", "Instagram", "Facebook", "Email", "YouTube"]

channel_weights = [0.30, 0.25, 0.20, 0.15, 0.10]

campaigns = {
    "Google Ads": ["Search_Campaign", "Shopping_Campaign"],
    "Instagram": ["Reels_Campaign", "Story_Campaign"],
    "Facebook": ["Awareness_Campaign", "Retargeting_Campaign"],
    "Email": ["Newsletter_Campaign", "Offer_Campaign"],
    "YouTube": ["Video_Campaign", "Product_Demo_Campaign"]
}

# Probability of progressing to each next stage.
# These are simulated assumptions, not real company results.
conversion_rates = {
    "Google Ads": (0.75, 0.35, 0.25),
    "Instagram": (0.65, 0.25, 0.18),
    "Facebook": (0.68, 0.28, 0.20),
    "Email": (0.85, 0.45, 0.35),
    "YouTube": (0.60, 0.22, 0.15)
}

devices = ["Mobile", "Desktop", "Tablet"]
device_weights = [0.60, 0.32, 0.08]

countries = ["India", "USA", "UK", "Canada", "Australia"]
country_weights = [0.55, 0.20, 0.10, 0.08, 0.07]

# --------------------------------------------------
# 3. GENERATE USER ATTRIBUTES
# --------------------------------------------------

users = []

for number in range(1, TOTAL_USERS + 1):

    user_id = f"U{number:06d}"

    channel = rng.choice(
        channels,
        p=channel_weights
    )

    device = rng.choice(
        devices,
        p=device_weights
    )

    country = rng.choice(
        countries,
        p=country_weights
    )

    campaign = rng.choice(campaigns[channel])

    users.append({
        "user_id": user_id,
        "channel": channel,
        "campaign": campaign,
        "device": device,
        "country": country
    })

users_df = pd.DataFrame(users)

# --------------------------------------------------
# 4. GENERATE FUNNEL EVENTS
# --------------------------------------------------

events = []

start_date = pd.Timestamp("2026-01-01")

for user in users_df.itertuples(index=False):

    probabilities = conversion_rates[user.channel]

    # Every generated user starts with an ad click.
    current_time = (
        start_date
        + pd.Timedelta(
            minutes=int(rng.integers(0, 90 * 24 * 60))
        )
    )

    def add_event(event_name, timestamp):
        events.append({
            "event_id": f"E{len(events) + 1:08d}",
            "user_id": user.user_id,
            "event": event_name,
            "event_timestamp": timestamp,
            "channel": user.channel,
            "campaign": user.campaign,
            "device": user.device,
            "country": user.country
        })

    add_event("ad_click", current_time)

    # Stage 1: Landing page visit
    if rng.random() < probabilities[0]:

        current_time += pd.Timedelta(
            minutes=int(rng.integers(1, 30))
        )

        add_event("landing_page", current_time)

        # Stage 2: Signup
        if rng.random() < probabilities[1]:

            current_time += pd.Timedelta(
                hours=int(rng.integers(1, 72))
            )

            add_event("signup", current_time)

            # Stage 3: Purchase
            if rng.random() < probabilities[2]:

                current_time += pd.Timedelta(
                    hours=int(rng.integers(1, 120))
                )

                add_event("purchase", current_time)

# --------------------------------------------------
# 5. CREATE AND SAVE DATASET
# --------------------------------------------------

df = pd.DataFrame(events)

df["event_timestamp"] = pd.to_datetime(
    df["event_timestamp"]
)

df = df.sort_values(
    ["user_id", "event_timestamp"]
).reset_index(drop=True)

df.to_csv(OUTPUT_FILE, index=False)

# --------------------------------------------------
# 6. DATASET SUMMARY
# --------------------------------------------------

print("=" * 55)
print("MARKETING FUNNEL DATASET GENERATED SUCCESSFULLY")
print("=" * 55)

print(f"Total users: {TOTAL_USERS:,}")
print(f"Total events: {len(df):,}")
print(f"Unique users: {df['user_id'].nunique():,}")

print("\nEvent distribution:")
print(df["event"].value_counts())

print("\nChannel distribution:")
print(users_df["channel"].value_counts())

print(f"\nSaved file: {OUTPUT_FILE}")
print("=" * 55)

