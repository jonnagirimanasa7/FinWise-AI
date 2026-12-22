
def create_budget_plan(income, transactions):

    # 50-30-20 budget rule
    needs_budget = income * 0.50
    wants_budget = income * 0.30
    savings_target = income * 0.20

    needs_spent = 0
    wants_spent = 0

    # Essential expense categories
    essential_categories = [
        "food",
        "rent",
        "shelter",
        "housing",
        "medical",
        "health",
        "transport",
        "education",
        "utilities"
    ]

    # Analyze expense transactions
    for transaction in transactions:

        if transaction["transaction_type"] == "Expense":

            category = (transaction["category"] or "").strip().lower()
            amount = float(transaction["amount"])

            if category in essential_categories:
                needs_spent += amount
            else:
                wants_spent += amount

    # Calculate total expenses and balance
    total_spent = needs_spent + wants_spent
    remaining_balance = income - total_spent

    # Generate budget suggestion
    if income <= 0:
        suggestion = "Please add your income to create a budget plan."

    elif remaining_balance < 0:
        suggestion = (
            "Your expenses are higher than your income. "
            "Reduce unnecessary expenses."
        )

    elif needs_spent > needs_budget:
        suggestion = (
            "Your essential expenses are above the recommended budget. "
            "Try to control them."
        )

    elif wants_spent > wants_budget:
        suggestion = (
            "Your wants spending is above the recommended budget. "
            "Reduce unnecessary purchases."
        )

    else:
        suggestion = (
            "Good budgeting! Your expenses are within the recommended limits. "
            "Try to maintain your savings."
        )

    return {
        "needs_budget": needs_budget,
        "wants_budget": wants_budget,
        "savings_target": savings_target,
        "needs_spent": needs_spent,
        "wants_spent": wants_spent,
        "total_spent": total_spent,
        "remaining_balance": remaining_balance,
        "suggestion": suggestion
    }
