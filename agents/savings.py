
def calculate_savings_goal(income, expenses, goal_amount):

    # Calculate current savings
    current_savings = income - expenses

    # Avoid negative savings
    current_savings = max(current_savings, 0)

    # Calculate remaining amount
    remaining_amount = max(goal_amount - current_savings, 0)

    # Calculate progress percentage
    if goal_amount > 0:
        progress = (current_savings / goal_amount) * 100
    else:
        progress = 0

    # Limit progress to 100%
    progress = min(progress, 100)

    # Generate suggestion
    if goal_amount <= 0:
        suggestion = "Please enter a valid savings goal."

    elif current_savings >= goal_amount:
        suggestion = "Congratulations! You have reached your savings goal."

    else:
        suggestion = (
            f"You need to save ₹{remaining_amount:.2f} more "
            "to reach your savings goal."
        )

    return {
        "goal_amount": goal_amount,
        "current_savings": current_savings,
        "remaining_amount": remaining_amount,
        "progress": round(progress, 2),
        "suggestion": suggestion
    }
