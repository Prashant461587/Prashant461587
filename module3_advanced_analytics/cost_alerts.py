
import pandas as pd
from pathlib import Path

# Folder paths
BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "output"

# Load 90-day unit economics data
df = pd.read_csv(OUTPUT_DIR / "unit_economics.csv")

# Sort by date
df["date"] = pd.to_datetime(df["date"])
df = df.sort_values("date").reset_index(drop=True)

# Calculate daily cost change percentage
df["cost_change_percent"] = (
    df["cost"].pct_change() * 100
).fillna(0)

# Generate cost alerts
threshold = 20

df["alert"] = df["cost_change_percent"].apply(
    lambda change: (
        "HIGH COST ALERT"
        if change > threshold
        else "NORMAL"
    )
)

# Save required columns
alert_output = df[
    ["date", "cost", "cost_change_percent", "alert"]
].copy()

alert_output.to_csv(
    OUTPUT_DIR / "cost_alerts.csv",
    index=False
)

# Display results
print("\nCLOUD COST ALERT RESULTS")

display_df = alert_output.copy()
display_df["cost"] = display_df["cost"].round(2)
display_df["cost_change_percent"] = (
    display_df["cost_change_percent"].round(2)
)

print(display_df.to_string(index=False))

print("\nCost alert analysis completed successfully!")
print("Total records:", len(df))
print(
    "Total alerts:",
    (df["alert"] == "HIGH COST ALERT").sum()
)
print("Alert threshold:", threshold, "%")
