def calculate_total_expenses(expenses):
    total = 0

    for expense in expenses:
        total += expense

    return total


def add_expense(amount):
    if amount > 0:
        return "Expense added successfully"
    else:
        return "Invalid expense amount"