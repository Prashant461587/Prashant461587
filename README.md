# FinOpsFlow – Cloud Cost Optimization and Analytics

## Project Overview
FinOpsFlow is a cloud cost optimization and analytics project designed to analyze cloud expenditure, calculate unit economics, detect unusual cost patterns, and generate cost alerts.

## Module 3 – Advanced Analytics
This module focuses on:

1. Unit Economics Analysis
2. Cost Per Active User
3. Cost Per Premium User
4. Service-Wise Cost Distribution
5. Anomaly Detection using Isolation Forest
6. Threshold-Based Cloud Cost Alerts

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- PyArrow
- DuckDB
- Matplotlib
- Seaborn

## Project Structure
```text
FinOps Flow/
├── requirements.txt
├── README.md
├── venv/
└── module3_advanced_analytics/
    ├── data/
    ├── output/
    ├── unit_economics.py
    ├── anomaly_detection.py
    ├── cost_alerts.py
    └── main.py
```

## Installation
Install the required libraries:

```bash
pip install -r requirements.txt
```

## Run the Project
From the project root directory, execute:

```powershell
.\venv\Scripts\python.exe .\module3_advanced_analytics\main.py
```

## Output Files
The module generates:

- `unit_economics.csv` – Daily cloud cost and user economics.
- `service_cost.csv` – Service-wise cloud cost distribution.
- `anomaly_results.csv` – Detected cost anomalies.
- `cost_alerts.csv` – Threshold-based cost alerts.

## Current Status
Module 3 has been successfully developed and tested using synthetic/demo data.

Integration with actual billing and operational user data is pending.

## Team Project
FinOpsFlow – Cloud Financial Operations and Analytics.