import os
import logging
from decimal import Decimal, InvalidOperation
from datetime import date
from flask import (
    Flask, render_template, request,
    redirect, url_for, flash
)
from database import (
    get_db, close_db, init_db,
    get_all_expenses, add_expense,
    get_expense, update_expense,
    delete_expense
)

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY", "dev-secret-key-change-before-deployment"
)

app.config["DATABASE"] = os.path.join(
    app.instance_path, "expenses.db"
)

os.makedirs(app.instance_path, exist_ok=True)

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

app.teardown_appcontext(close_db)

with app.app_context():
    init_db()

def validate_expense(form):
    title = form.get("title", "").strip()
    category = form.get("category", "").strip()
    expense_date = form.get("expense_date", "").strip()

    try:
        amount = Decimal(form.get("amount", ""))
    except (InvalidOperation, ValueError):
        raise ValueError("Enter a valid expense amount.")

    if not title or not category or not expense_date:
        raise ValueError("All fields are required.")

    if len(title) > 100 or len(category) > 50:
        raise ValueError("Title or category is too long.")

    if not amount.is_finite() or amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    try:
        date.fromisoformat(expense_date)
    except ValueError:
        raise ValueError("Enter a valid date.")

    return title, float(amount), category, expense_date

@app.route("/")
def index():
    expenses = get_all_expenses()

    total = sum(
        (Decimal(str(item["amount"])) for item in expenses),
        Decimal("0")
    )

    return render_template(
        "index.html",
        expenses=expenses,
        total=total
    )

@app.route("/add", methods=["POST"])
def add():
    try:
        data = validate_expense(request.form)

        add_expense(*data)

        logging.info("Expense added successfully.")
        flash("Expense added successfully!", "success")

    except ValueError as error:
        flash(str(error), "error")

    except Exception:
        logging.exception("Error adding expense.")
        flash("Something went wrong.", "error")

    return redirect(url_for("index"))

@app.route("/edit/<int:expense_id>", methods=["GET", "POST"])
def edit(expense_id):
    expense = get_expense(expense_id)

    if expense is None:
        return "Expense not found", 404

    if request.method == "POST":
        try:
            data = validate_expense(request.form)

            update_expense(expense_id, *data)

            logging.info("Expense updated: %s", expense_id)
            flash("Expense updated successfully!", "success")

            return redirect(url_for("index"))

        except ValueError as error:
            flash(str(error), "error")

        except Exception:
            logging.exception("Error updating expense.")
            flash("Something went wrong.", "error")

    return render_template(
        "index.html",
        expenses=get_all_expenses(),
        total=sum(
            (Decimal(str(item["amount"])) for item in get_all_expenses()),
            Decimal("0")
        ),
        edit_expense=expense
    )

@app.route("/delete/<int:expense_id>", methods=["POST"])
def delete(expense_id):
    try:
        if delete_expense(expense_id):
            logging.info("Expense deleted: %s", expense_id)
            flash("Expense deleted successfully!", "success")
        else:
            flash("Expense not found.", "error")

    except Exception:
        logging.exception("Error deleting expense.")
        flash("Something went wrong.", "error")

    return redirect(url_for("index"))

@app.errorhandler(404)
def not_found(error):
    return "Page not found", 404

@app.errorhandler(500)
def server_error(error):
    logging.exception("Internal server error.")
    return "Internal server error", 500

if __name__ == "__main__":
    app.run(debug=True)