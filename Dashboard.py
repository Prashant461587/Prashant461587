# Dashboard Analytics 
# Shows total, average and category-wise expense summary

def dashboard_summary(expenses):
    """Calculate dashboard analytics for FinOpsFlow"""
    if not expenses:
        return "No expenses yet!"

    total = sum(item["amount"] for item in expenses)
    average = total / len(expenses)

    # Category wise total
    category_total = {}
    for item in expenses:
        category = item["category"]
        category_total[category] = category_total.get(category, 0) + item["amount"]

    print(f"Total Expense: {total}")
    print(f"Average Expense: {average:.2f}")
    print(f"Total Transactions: {len(expenses)}")
    print("Category Wise Breakdown:")
    for cat, amt in category_total.items():
        print(f" - {cat}: {amt}")

    return category_total

# Example test
my_expenses = [
    {"amount": 500, "category": "Food"},
    {"amount": 1200, "category": "Travel"},
    {"amount": 800, "category": "Food"},
]
dashboard_summary(my_expenses)

# Dashboard analytics summary section
def get_dashboard_summary(total_income, total_expense):
    """Calculate savings and expense percentage for dashboard"""
    savings = total_income - total_expense
    expense_percentage = (total_expense / total_income * 100) if total_income > 0 else 0
    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "savings": savings,
        "expense_percentage": round(expense_percentage, 2)
    }
