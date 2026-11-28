import os
import csv
import io
import logging
from datetime import date
from pathlib import Path

from flask import (
    Flask, render_template, request, redirect,
    url_for, flash, make_response
)

from database import (
    init_db,
    get_all_expenses,
    add_expense,
    get_expense,
    update_expense,
    delete_expense
)

BASE_DIR = Path(__file__).resolve().parent

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY", "local-development-key-change-this"
)
app.config["DATABASE"] = str(BASE_DIR / "instance" / "expenses.db")

logging.basicConfig(
    filename=BASE_DIR / "app.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

CATEGORIES = [
    "Food", "Travel", "Shopping", "Education",
    "Bills", "Health", "Entertainment", "Other"
]


def database_path():
    return app.config["DATABASE"]


def get_dashboard(expenses):
    today = date.today()
    monthly_total = 0.0
    total = 0.0
    category_totals = {}

    for expense in expenses:
        amount = float(expense["amount"])
        total += amount

        category = expense["category"]
        category_totals[category] = (
            category_totals.get(category, 0) + amount
        )

        if str(expense["expense_date"]).startswith(
            today.strftime("%Y-%m")
        ):
            monthly_total += amount

    categories = [
        {"name": name, "total": round(value, 2)}
        for name, value in category_totals.items()
    ]

    count = len(expenses)

    return {
        "total": round(total, 2),
        "monthly_total": round(monthly_total, 2),
        "expense_count": count,
        "average": round(total / count, 2) if count else 0,
        "categories": categories
    }


@app.route("/")
def index():
    expenses = get_all_expenses(database_path())
    edit_id = request.args.get("edit", type=int)
    edit_expense = (
        get_expense(edit_id, database_path())
        if edit_id else None
    )

    return render_template(
        "index.html",
        expenses=expenses,
        dashboard=get_dashboard(expenses),
        edit_expense=edit_expense,
        categories=CATEGORIES,
        today=date.today().isoformat()
    )


@app.route("/add", methods=["POST"])
def add():
    title = request.form.get("title", "").strip()
    amount_text = request.form.get("amount", "").strip()
    category = request.form.get("category", "").strip()
    expense_date = request.form.get("expense_date", "").strip()

    try:
        amount = float(amount_text)
    except (ValueError, TypeError):
        amount = 0

    if not title or len(title) > 100:
        flash("Enter a valid expense title.", "error")
    elif amount <= 0:
        flash("Enter an amount greater than zero.", "error")
    elif category not in CATEGORIES:
        flash("Select a valid category.", "error")
    else:
        try:
            date.fromisoformat(expense_date)
            add_expense(
                title, amount, category,
                expense_date, database_path()
            )
            logging.info("Expense added: %s", title)
            flash("Expense added successfully!", "success")
        except ValueError:
            flash("Select a valid expense date.", "error")

    return redirect(url_for("index"))


@app.route("/edit/<int:expense_id>", methods=["POST"])
def edit(expense_id):
    existing = get_expense(expense_id, database_path())

    if existing is None:
        flash("Expense not found.", "error")
        return redirect(url_for("index"))

    title = request.form.get("title", "").strip()
    amount_text = request.form.get("amount", "").strip()
    category = request.form.get("category", "").strip()
    expense_date = request.form.get("expense_date", "").strip()

    try:
        amount = float(amount_text)
    except (ValueError, TypeError):
        amount = 0

    if not title or len(title) > 100:
        flash("Enter a valid expense title.", "error")
    elif amount <= 0:
        flash("Enter an amount greater than zero.", "error")
    elif category not in CATEGORIES:
        flash("Select a valid category.", "error")
    else:
        try:
            date.fromisoformat(expense_date)
            update_expense(
                expense_id, title, amount, category,
                expense_date, database_path()
            )
            logging.info("Expense updated: %s", expense_id)
            flash("Expense updated successfully!", "success")
        except ValueError:
            flash("Select a valid expense date.", "error")

    return redirect(url_for("index"))


@app.route("/delete/<int:expense_id>", methods=["POST"])
def delete(expense_id):
    delete_expense(expense_id, database_path())
    logging.info("Expense deleted: %s", expense_id)
    flash("Expense deleted successfully!", "success")
    return redirect(url_for("index"))


@app.route("/export/csv")
def export_csv():
    expenses = get_all_expenses(database_path())

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "ID", "Title", "Amount", "Category", "Date"
    ])

    for expense in expenses:
        writer.writerow([
            expense["id"],
            expense["title"],
            expense["amount"],
            expense["category"],
            expense["expense_date"]
        ])

    response = make_response(output.getvalue())
    response.headers["Content-Disposition"] = (
        "attachment; filename=spendwise_expenses.csv"
    )
    response.headers["Content-Type"] = "text/csv"
    return response


with app.app_context():
    init_db(app.config["DATABASE"])


if __name__ == "__main__":
    app.run(debug=True)
