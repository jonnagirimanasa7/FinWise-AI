<<<<<<< HEAD

def get_recommendation(income, expenses):

    if income <= 0:
        return "Please add your income to get financial recommendations."

    savings = income - expenses
    expense_percentage = (expenses / income) * 100

    if expenses > income:
        return (
            "Warning! Your expenses are higher than your income. "
            "Reduce unnecessary spending and manage your budget carefully."
        )

    elif expense_percentage >= 80:
        return (
            "Your expenses are high. Try to reduce unnecessary spending "
            "and save more money."
        )

    elif expense_percentage >= 40:
        return (
            "You are managing your expenses reasonably well. "
            "Try to save more money regularly."
        )

    else:
        return (
            "Excellent! You are managing your expenses well. "
            "Good job! You can save more money."
        )
=======

def get_recommendation(income, expenses):

    if income <= 0:
        return "Please add your income to get financial recommendations."

    savings = income - expenses
    expense_percentage = (expenses / income) * 100

    if expenses > income:
        return (
            "Warning! Your expenses are higher than your income. "
            "Reduce unnecessary spending and manage your budget carefully."
        )

    elif expense_percentage >= 80:
        return (
            "Your expenses are high. Try to reduce unnecessary spending "
            "and save more money."
        )

    elif expense_percentage >= 40:
        return (
            "You are managing your expenses reasonably well. "
            "Try to save more money regularly."
        )

    else:
        return (
            "Excellent! You are managing your expenses well. "
            "Good job! You can save more money."
        )
>>>>>>> eba46a18137bfa7dd69a3ad5eb718eb88bb00c8a
