

import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

modules = [
    "unit_economics.py",
    "anomaly_detection.py",
    "cost_alerts.py"
]

print("\n================================")
print(" FINOPSFLOW - MODULE 3")
print(" ADVANCED ANALYTICS")
print("================================")

for module in modules:
    print(f"\nRunning {module}...\n")

    subprocess.run(
        [sys.executable, str(BASE_DIR / module)],
        check=True
    )

print("\n================================")
print("ALL MODULES EXECUTED SUCCESSFULLY")
print("================================")
