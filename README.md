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

1. Clone the repository.

2. Create a virtual environment.

   python -m venv .venv

3. Activate the environment.

   Windows:
   .venv\Scripts\activate

4. Install dependencies.

   pip install -r requirements.txt

## Run the Application

python app.py

Open your browser:

http://127.0.0.1:5000/

## Run Tests

Install pytest:

pip install pytest

Execute:

python -m pytest -v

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