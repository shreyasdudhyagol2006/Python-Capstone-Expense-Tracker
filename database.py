
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_DATABASE = BASE_DIR / "instance" / "expenses.db"


def get_db(database_path=None):
    path = Path(database_path) if database_path else DEFAULT_DATABASE
    path.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    return connection


def init_db(database_path=None):
    with get_db(database_path) as db:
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


def get_all_expenses(database_path=None):
    with get_db(database_path) as db:
        return db.execute("""
            SELECT * FROM expenses
            ORDER BY expense_date DESC, id DESC
        """).fetchall()


def add_expense(title, amount, category, expense_date, database_path=None):
    with get_db(database_path) as db:
        db.execute("""
            INSERT INTO expenses (title, amount, category, expense_date)
            VALUES (?, ?, ?, ?)
        """, (title, amount, category, expense_date))
        db.commit()


def get_expense(expense_id, database_path=None):
    with get_db(database_path) as db:
        return db.execute(
            "SELECT * FROM expenses WHERE id = ?",
            (expense_id,)
        ).fetchone()


def update_expense(
    expense_id, title, amount, category, expense_date,
    database_path=None
):
    with get_db(database_path) as db:
        db.execute("""
            UPDATE expenses
            SET title = ?, amount = ?, category = ?, expense_date = ?
            WHERE id = ?
        """, (title, amount, category, expense_date, expense_id))
        db.commit()


def delete_expense(expense_id, database_path=None):
    with get_db(database_path) as db:
        db.execute(
            "DELETE FROM expenses WHERE id = ?",
            (expense_id,)
        )
        db.commit()
