
def analyze_expenses(transactions):

    category_totals = {}

    # Calculate expenses category-wise
    for transaction in transactions:

        if transaction["transaction_type"] == "Expense":

            category = transaction["category"]
            amount = transaction["amount"]

            if category in category_totals:
                category_totals[category] += amount
            else:
                category_totals[category] = amount

    # Check whether expenses are available
    if not category_totals:
        return {
            "category_totals": {},
            "highest_category": "No expenses yet",
            "highest_amount": 0,
            "suggestion": "Add expenses to receive spending analysis."
        }

    # Find highest spending category
    highest_category = max(category_totals, key=category_totals.get)
    highest_amount = category_totals[highest_category]

    # Generate suggestion
    suggestion = (
        f"You are spending the most on {highest_category}. "
        "Try to reduce unnecessary spending in this category."
    )

    return {
        "category_totals": category_totals,
        "highest_category": highest_category,
        "highest_amount": highest_amount,
        "suggestion": suggestion
    }
