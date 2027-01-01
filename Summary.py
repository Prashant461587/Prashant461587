# service_cost_summary.py
# FinOpsFlow: Service-wise cloud cost summary

from collections import defaultdict

# Sample billing data: (service, cost)
billing_data = [
    ("EC2", 120.50),
    ("S3", 45.20),
    ("EC2", 80.00),
    ("RDS", 95.75),
    ("S3", 30.10),
    ("Lambda", 12.40),
]

def service_wise_summary(data):
    summary = defaultdict(float)
    for service, cost in data:
        summary[service] += cost
    return dict(sorted(summary.items(), key=lambda x: x[1], reverse=True))

if __name__ == "__main__":
    summary = service_wise_summary(billing_data)
    total = sum(summary.values())

    print("=" * 40)
    print(" FINOPSFLOW - SERVICE COST SUMMARY")
    print("=" * 40)

    for service, cost in summary.items():
        percent = (cost / total) * 100 if total else 0
        print(f"{service:10} | ${cost:8.2f} | {percent:5.1f}%")

    print("-" * 40)
    print(f"{'TOTAL':10} | ${total:8.2f} | 100.0%")
