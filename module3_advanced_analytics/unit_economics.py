
import pandas as pd
import numpy as np
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"

DATA_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)

# Generate 90 days of synthetic data
rng = np.random.default_rng(42)

dates = pd.date_range(
    start="2026-09-20",
    periods=90,
    freq="D"
)

# Cloud services
services = {
    "EC2": 420,
    "S3": 110,
    "RDS": 190
}

billing_records = []

for day_index, date in enumerate(dates):

    # Gradual cost growth
    growth = 1 + (day_index * 0.0015)

    # Small weekend cost variation
    weekend_factor = 0.95 if date.weekday() >= 5 else 1.0

    # Generate service-wise costs
    for service, base_cost in services.items():

        noise = rng.normal(1.0, 0.06)

        cost = (
            base_cost
            * growth
            * weekend_factor
            * noise
        )

        # Inject a few cost spikes for testing
        if day_index in [24, 55, 78]:
            cost *= 1.8

        billing_records.append({
            "date": date,
            "service": service,
            "cost": round(max(cost, 0), 2)
        })

# Create billing DataFrame
billing = pd.DataFrame(billing_records)

# Generate daily user data
user_records = []

for day_index, date in enumerate(dates):

    active_users = int(
        100 + (day_index * 2)
        + rng.integers(-5, 6)
    )

    premium_users = int(
        active_users * 0.25
        + rng.integers(-2, 3)
    )

    premium_users = max(1, min(premium_users, active_users))

    user_records.append({
        "date": date,
        "active_users": active_users,
        "premium_users": premium_users
    })

users = pd.DataFrame(user_records)

# Daily total cloud cost
daily_cost = (
    billing.groupby("date")["cost"]
    .sum()
    .reset_index()
)

# Merge billing and user data
result = pd.merge(
    daily_cost,
    users,
    on="date",
    how="inner"
)

# Unit economics calculations
result["cost_per_active_user"] = (
    result["cost"] / result["active_users"]
)

result["cost_per_premium_user"] = (
    result["cost"] / result["premium_users"]
)

# Service-wise cost analysis
service_cost = (
    billing.groupby("service")["cost"]
    .sum()
    .reset_index()
)

# Save outputs
result.to_csv(
    OUTPUT_DIR / "unit_economics.csv",
    index=False
)

service_cost.to_csv(
    OUTPUT_DIR / "service_cost.csv",
    index=False
)

print("\nUNIT ECONOMICS RESULTS")
print("Total daily records:", len(result))
print("Start date:", result["date"].min().date())
print("End date:", result["date"].max().date())
print("Total cloud cost:", round(result["cost"].sum(), 2))

print("\nFIRST 10 DAYS")
display_df = result.head(10).copy()

numeric_columns = display_df.select_dtypes(
    include="number"
).columns

display_df[numeric_columns] = display_df[numeric_columns].round(2)

print(display_df.to_string(index=False))

print("\nSERVICE-WISE COST")
print(service_cost.to_string(index=False))

print("\nFiles saved successfully in output folder!")
