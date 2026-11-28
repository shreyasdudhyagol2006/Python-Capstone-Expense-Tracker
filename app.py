import csv
import io
import logging
import os
from collections import defaultdict
from datetime import date
from decimal import Decimal, InvalidOperation

from flask import Flask, Response, flash, redirect, render_template, request, url_for

from database import (
    add_expense, close_db, delete_expense, get_all_expenses,
    get_expense, init_db, update_expense,
)

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-only-change-this-secret")
app.config["DATABASE"] = os.path.join(app.instance_path, "expenses.db")
os.makedirs(app.instance_path, exist_ok=True)

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
app.teardown_appcontext(close_db)

with app.app_context():
    init_db()


def validate_expense(form):
    title = form.get("title", "").strip()
    category = form.get("category", "").strip()
    expense_date = form.get("expense_date", "").strip()

    try:
        amount = Decimal(form.get("amount", "").strip())
    except (InvalidOperation, ValueError):
        raise ValueError("Please enter a valid amount.")

    allowed_categories = {
        "Food", "Travel", "Shopping", "Education",
        "Bills", "Health", "Entertainment", "Other",
    }

    if not title or not category or not expense_date:
        raise ValueError("Please fill in every field.")
    if len(title) > 100:
        raise ValueError("Expense name must be 100 characters or fewer.")
    if category not in allowed_categories:
        raise ValueError("Please choose a valid category.")
    if not amount.is_finite() or amount <= 0 or amount > Decimal("999999999"):
        raise ValueError("Amount must be greater than zero.")
    try:
        date.fromisoformat(expense_date)
    except ValueError:
        raise ValueError("Please enter a valid date.")

    return title, float(amount), category, expense_date


def build_dashboard(expenses):
    today = date.today()
    total = Decimal("0")
    this_month = Decimal("0")
    category_totals = defaultdict(float)
    month_totals = defaultdict(float)

    for item in expenses:
        amount = Decimal(str(item["amount"]))
        total += amount
        item_date = date.fromisoformat(item["expense_date"])
        if item_date.year == today.year and item_date.month == today.month:
            this_month += amount
        category_totals[item["category"]] += float(amount)
        month_totals[item_date.strftime("%b %Y")] += float(amount)

    months = []
    for offset in range(5, -1, -1):
        month_num = today.month - offset
        year = today.year
        while month_num <= 0:
            month_num += 12
            year -= 1
        month_date = date(year, month_num, 1)
        label = month_date.strftime("%b %Y")
        months.append({"month": label, "amount": round(month_totals.get(label, 0), 2)})

    categories = [
        {"name": name, "amount": round(amount, 2)}
        for name, amount in sorted(category_totals.items(), key=lambda pair: pair[1], reverse=True)
    ]
    average = total / len(expenses) if expenses else Decimal("0")

    return {
        "total": round(total, 2),
        "monthly_total": round(this_month, 2),
        "average": round(average, 2),
        "expense_count": len(expenses),
        "categories": categories,
        "monthly_data": months,
    }


def render_dashboard(edit_expense=None):
    expenses = get_all_expenses()
    dashboard = build_dashboard(expenses)
    return render_template(
        "index.html",
        expenses=expenses,
        dashboard=dashboard,
        edit_expense=edit_expense,
        today=date.today().isoformat(),
    )


@app.route("/")
def index():
    return render_dashboard()


@app.route("/add", methods=["POST"])
def add():
    try:
        add_expense(*validate_expense(request.form))
        flash("Expense added successfully.", "success")
        logging.info("Expense added.")
    except ValueError as error:
        flash(str(error), "error")
    except Exception:
        logging.exception("Unable to add expense.")
        flash("Something went wrong while adding the expense.", "error")
    return redirect(url_for("index"))


@app.route("/edit/<int:expense_id>", methods=["GET", "POST"])
def edit(expense_id):
    item = get_expense(expense_id)
    if item is None:
        return "Expense not found", 404

    if request.method == "POST":
        try:
            update_expense(expense_id, *validate_expense(request.form))
            flash("Expense updated successfully.", "success")
            logging.info("Expense updated: %s", expense_id)
            return redirect(url_for("index"))
        except ValueError as error:
            flash(str(error), "error")
        except Exception:
            logging.exception("Unable to update expense.")
            flash("Something went wrong while updating the expense.", "error")
    return render_dashboard(edit_expense=item)


@app.route("/delete/<int:expense_id>", methods=["POST"])
def delete(expense_id):
    try:
        if delete_expense(expense_id):
            flash("Expense deleted.", "success")
            logging.info("Expense deleted: %s", expense_id)
        else:
            flash("Expense not found.", "error")
    except Exception:
        logging.exception("Unable to delete expense.")
        flash("Something went wrong while deleting the expense.", "error")
    return redirect(url_for("index"))


@app.route("/export/csv")
def export_csv():
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["ID", "Expense Name", "Amount", "Category", "Date"])
    for item in get_all_expenses():
        writer.writerow([
            item["id"], item["title"], item["amount"],
            item["category"], item["expense_date"],
        ])
    return Response(
        "\ufeff" + output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=spendwise_expenses.csv"},
    )


@app.errorhandler(404)
def not_found(_error):
    return "Page not found", 404


@app.errorhandler(500)
def server_error(_error):
    logging.exception("Internal server error.")
    return "Internal server error", 500


if __name__ == "__main__":
    app.run(debug=True)
