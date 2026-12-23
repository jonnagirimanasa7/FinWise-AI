
from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
import os

from werkzeug.security import generate_password_hash, check_password_hash

from recommendation import get_recommendation
from agents.analysis import analyze_expenses
from agents.budget import create_budget_plan
from agents.savings import calculate_savings_goal


# Flask Application
app = Flask(__name__)

app.secret_key = os.environ.get(
    "SECRET_KEY",
    "personal_finance_agent_secret_key"
)


# Database Configuration
DATABASE = os.environ.get(
    "DATABASE_PATH",
    os.path.join("database", "finance.db")
)


# Database Connection
def get_db():
    db_folder = os.path.dirname(DATABASE)

    if db_folder:
        os.makedirs(db_folder, exist_ok=True)

    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row

    return conn


# Create Database Tables
def create_tables():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            transaction_type TEXT NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            description TEXT,
            date TEXT DEFAULT CURRENT_DATE
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS savings_goals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER UNIQUE,
            goal_amount REAL NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    conn.commit()
    conn.close()


# Get Financial Data
def get_financial_data():

    conn = get_db()
    user_id = session["user_id"]

    transactions = conn.execute(
        """
        SELECT * FROM transactions
        WHERE user_id = ?
        ORDER BY id DESC
        """,
        (user_id,)
    ).fetchall()

    income = conn.execute(
        """
        SELECT SUM(amount)
        FROM transactions
        WHERE user_id = ?
        AND transaction_type = 'Income'
        """,
        (user_id,)
    ).fetchone()[0] or 0

    expenses = conn.execute(
        """
        SELECT SUM(amount)
        FROM transactions
        WHERE user_id = ?
        AND transaction_type = 'Expense'
        """,
        (user_id,)
    ).fetchone()[0] or 0

    savings_goal = conn.execute(
        """
        SELECT goal_amount
        FROM savings_goals
        WHERE user_id = ?
        """,
        (user_id,)
    ).fetchone()

    conn.close()

    balance = income - expenses

    goal_amount = (
        savings_goal["goal_amount"]
        if savings_goal else 0
    )

    return {
        "transactions": transactions,
        "income": income,
        "expenses": expenses,
        "balance": balance,
        "goal_amount": goal_amount
    }


# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")


# REGISTRATION
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form.get(
            "username", ""
        ).strip()

        email = request.form.get(
            "email", ""
        ).strip().lower()

        password = request.form.get(
            "password", ""
        )

        if not username or not email or not password:
            flash("Please fill in all fields.")
            return render_template("register.html")

        if len(password) < 8:
            flash("Password must be at least 8 characters.")
            return render_template("register.html")

        hashed_password = generate_password_hash(password)

        conn = get_db()

        try:
            conn.execute(
                """
                INSERT INTO users (username, email, password)
                VALUES (?, ?, ?)
                """,
                (username, email, hashed_password)
            )

            conn.commit()

            flash("Registration successful! Please login.")

            return redirect(url_for("login"))

        except sqlite3.IntegrityError:
            flash("Registration could not be completed.")

        finally:
            conn.close()

    return render_template("register.html")


# LOGIN
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get(
            "email", ""
        ).strip().lower()

        password = request.form.get(
            "password", ""
        )

        conn = get_db()

        user = conn.execute(
            """
            SELECT * FROM users
            WHERE email = ?
            """,
            (email,)
        ).fetchone()

        conn.close()

        if user and check_password_hash(
            user["password"], password
        ):

            session["user_id"] = user["id"]
            session["username"] = user["username"]

            return redirect(url_for("dashboard"))

        flash("Invalid email or password.")

    return render_template("login.html")


# DASHBOARD
@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    data = get_financial_data()

    return render_template(
        "dashboard.html",
        username=session["username"],
        income=data["income"],
        expenses=data["expenses"],
        balance=data["balance"]
    )


# TRANSACTIONS
@app.route("/transactions")
def transactions():

    if "user_id" not in session:
        return redirect(url_for("login"))

    data = get_financial_data()

    return render_template(
        "transactions.html",
        username=session["username"],
        transactions=data["transactions"]
    )


# ADD TRANSACTION
@app.route("/add_transaction", methods=["POST"])
def add_transaction():

    if "user_id" not in session:
        return redirect(url_for("login"))

    transaction_type = request.form.get(
        "transaction_type", ""
    )

    category = request.form.get(
        "category", ""
    ).strip()

    description = request.form.get(
        "description", ""
    ).strip()

    try:
        amount = float(
            request.form.get("amount", 0)
        )

    except (ValueError, TypeError):
        flash("Please enter a valid amount.")
        return redirect(url_for("transactions"))

    if (
        transaction_type not in ["Income", "Expense"]
        or amount <= 0
        or not category
    ):
        flash("Please enter valid transaction details.")
        return redirect(url_for("transactions"))

    conn = get_db()

    conn.execute(
        """
        INSERT INTO transactions
        (user_id, transaction_type, category, amount, description)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            session["user_id"],
            transaction_type,
            category,
            amount,
            description
        )
    )

    conn.commit()
    conn.close()

    flash("Transaction added successfully!")

    return redirect(url_for("transactions"))


# DELETE TRANSACTION
@app.route("/delete_transaction/<int:transaction_id>", methods=["POST"])
def delete_transaction(transaction_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db()

    conn.execute(
        """
        DELETE FROM transactions
        WHERE id = ? AND user_id = ?
        """,
        (transaction_id, session["user_id"])
    )

    conn.commit()
    conn.close()

    flash("Transaction deleted successfully!")

    return redirect(url_for("transactions"))


# EXPENSE ANALYSIS
@app.route("/expense-analysis")
def expense_analysis_page():

    if "user_id" not in session:
        return redirect(url_for("login"))

    data = get_financial_data()

    analysis = analyze_expenses(
        data["transactions"]
    )

    return render_template(
        "expense_analysis.html",
        username=session["username"],
        expense_analysis=analysis,
        expenses=data["expenses"]
    )


# BUDGET PLANNING
@app.route("/budget-planning")
def budget_planning_page():

    if "user_id" not in session:
        return redirect(url_for("login"))

    data = get_financial_data()

    budget_plan = create_budget_plan(
        data["income"],
        data["transactions"]
    )

    return render_template(
        "budget_planning.html",
        username=session["username"],
        budget_plan=budget_plan,
        income=data["income"]
    )


# SAVINGS GOALS
@app.route("/savings-goals")
def savings_goals_page():

    if "user_id" not in session:
        return redirect(url_for("login"))

    data = get_financial_data()

    savings_plan = calculate_savings_goal(
        data["income"],
        data["expenses"],
        data["goal_amount"]
    )

    return render_template(
        "savings_goals.html",
        username=session["username"],
        savings_plan=savings_plan
    )


# SET OR UPDATE SAVINGS GOAL
@app.route("/set_savings_goal", methods=["POST"])
def set_savings_goal():

    if "user_id" not in session:
        return redirect(url_for("login"))

    try:
        goal_amount = float(
            request.form.get("goal_amount", 0)
        )

        if goal_amount <= 0:
            flash("Please enter a valid savings goal.")
            return redirect(url_for("savings_goals_page"))

        conn = get_db()

        conn.execute(
            """
            INSERT INTO savings_goals
            (user_id, goal_amount)
            VALUES (?, ?)
            ON CONFLICT(user_id)
            DO UPDATE SET goal_amount = excluded.goal_amount
            """,
            (session["user_id"], goal_amount)
        )

        conn.commit()
        conn.close()

        flash("Savings goal saved successfully!")

    except (ValueError, TypeError):
        flash("Please enter a valid amount.")

    return redirect(url_for("savings_goals_page"))


# RECOMMENDATIONS
@app.route("/recommendations")
def recommendations_page():

    if "user_id" not in session:
        return redirect(url_for("login"))

    data = get_financial_data()

    income = data["income"]
    expenses = data["expenses"]
    balance = data["balance"]

    recommendation = get_recommendation(
        income, expenses
    )

    return render_template(
        "recommendations.html",
        username=session["username"],
        income=income,
        expenses=expenses,
        balance=balance,
        recommendation=recommendation
    )


# LOGOUT
@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("home"))


# INITIALIZE DATABASE
create_tables()


# RUN APPLICATION LOCALLY
if __name__ == "__main__":
    app.run(
        debug=False,
        use_reloader=False
    )
