
import pandas as pd
from pathlib import Path
from sklearn.ensemble import IsolationForest

# Folder paths
BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "output"

# Load 90-day unit economics data
file_path = OUTPUT_DIR / "unit_economics.csv"
df = pd.read_csv(file_path)

# Select features for anomaly detection
features = [
    "cost",
    "active_users",
    "premium_users",
    "cost_per_active_user"
]

X = df[features]

# Train Isolation Forest model
model = IsolationForest(
    contamination=0.05,
    random_state=42
)

df["anomaly_score"] = model.fit_predict(X)

# Convert prediction into readable labels
df["status"] = df["anomaly_score"].map({
    1: "Normal",
    -1: "Anomaly"
})

# Save anomaly results
result = df[
    ["date", "cost", "cost_per_active_user",
     "anomaly_score", "status"]
]

result.to_csv(
    OUTPUT_DIR / "anomaly_results.csv",
    index=False
)

print("\nANOMALY DETECTION RESULTS")
print(result.to_string(index=False))

print("\nAnomaly detection completed successfully!")
print("\nTotal records:", len(df))
print("Anomaly count:", (df["status"] == "Anomaly").sum())
print("Normal count:", (df["status"] == "Normal").sum())
