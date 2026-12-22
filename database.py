<<<<<<< HEAD
import sqlite3
import os

DB_PATH = "database/finance.db"

def create_tables():
    os.makedirs("database", exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT,
            amount REAL,
            description TEXT,
            date TEXT
        )
    """)

    conn.commit()
    conn.close()

=======
import sqlite3
import os

DB_PATH = "database/finance.db"

def create_tables():
    os.makedirs("database", exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT,
            amount REAL,
            description TEXT,
            date TEXT
        )
    """)

    conn.commit()
    conn.close()

>>>>>>> eba46a18137bfa7dd69a3ad5eb718eb88bb00c8a
create_tables()