import sqlite3
from flask import current_app, g

def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(
            current_app.config["DATABASE"]
        )
        g.db.row_factory = sqlite3.Row

    return g.db

def close_db(error=None):
    db = g.pop("db", None)

    if db is not None:
        db.close()

def init_db():
    db = get_db()

    db.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            expense_date TEXT NOT NULL
        )
    """)

    db.commit()

def get_all_expenses():
    db = get_db()

    return db.execute(
        "SELECT * FROM expenses ORDER BY expense_date DESC, id DESC"
    ).fetchall()

def add_expense(title, amount, category, expense_date):
    db = get_db()

    db.execute(
        """INSERT INTO expenses
        (title, amount, category, expense_date)
        VALUES (?, ?, ?, ?)""",
        (title, amount, category, expense_date)
    )

    db.commit()

def get_expense(expense_id):
    db = get_db()

    return db.execute(
        "SELECT * FROM expenses WHERE id = ?",
        (expense_id,)
    ).fetchone()

def update_expense(expense_id, title, amount, category, expense_date):
    db = get_db()

    cursor = db.execute(
        """UPDATE expenses
        SET title=?, amount=?, category=?, expense_date=?
        WHERE id=?""",
        (title, amount, category, expense_date, expense_id)
    )

    db.commit()

    return cursor.rowcount

def delete_expense(expense_id):
    db = get_db()

    cursor = db.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    db.commit()

    return cursor.rowcount