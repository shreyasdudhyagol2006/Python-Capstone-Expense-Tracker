# Python Expense Tracker

## Project Description

Python Expense Tracker is a web-based application
developed using Python, Flask, SQLite, HTML and CSS.

It helps users manage their daily expenses and
calculate their total spending.

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- Pytest

## Architecture

- `app.py` provides the Flask routes, validates submitted expense data, and renders the pages.
- `database.py` provides the SQLite operations used by the routes.
- `templates/index.html` renders the expense list and forms; `static/style.css` styles the page.
- `instance/expenses.db` stores expenses. The database and `expenses` table are initialized when the app starts.

The browser sends requests to Flask. Flask validates form input and calls the database functions; those functions read or update SQLite, and Flask then renders the updated page or redirects back to the expense list. Application events and unexpected errors are written to `app.log`.

## Features

1. Add expenses
2. View expenses
3. Edit expenses
4. Delete expenses
5. Calculate total expenses
6. Store expenses in SQLite database
7. Input validation
8. Exception handling
9. Logging

## Project Structure

Python_Capstone_Expense_Tracker/
- app.py
- database.py
- requirements.txt
- README.md
- .gitignore
- static/
  - style.css
- templates/
  - index.html
- tests/
  - test_app.py

## Installation

1. Clone the repository and open its directory.

   ```powershell
   git clone https://github.com/shreyasdudhyagol2006/Python-Capstone-Expense-Tracker.git
   cd Python-Capstone-Expense-Tracker
   ```

2. Create and activate a virtual environment.

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. Install dependencies.

   ```powershell
   python -m pip install -r requirements.txt
   ```

## Run the Application

```powershell
python app.py
```

Open your browser:

http://127.0.0.1:5000/

## Run Tests

Install pytest:

```powershell
python -m pytest -v
```

## Database Schema

Database: SQLite

Table: expenses

| Column | Type |
|---|---|
| id | INTEGER PRIMARY KEY |
| title | TEXT |
| amount | REAL |
| category | TEXT |
| expense_date | TEXT |

The database is created automatically.

## Author

Python Capstone Project