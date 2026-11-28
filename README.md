
# SpendWise PRO – Python Expense Tracker

SpendWise PRO is a personal expense management web application built using Python, Flask, SQLite, HTML, CSS and JavaScript.

## Features

- Dashboard with total expenses and monthly spending
- Add, edit and delete expenses
- Category-wise expense management
- Expense breakdown chart using Chart.js
- Monthly budget planner
- Search and category filtering
- Sort transactions by date and amount
- Export expense records to CSV
- Dark and light theme
- Responsive user interface
- SQLite database storage
- Input validation and logging

## Technologies Used

- Python
- Flask
- SQLite
- HTML5
- CSS3
- JavaScript
- Chart.js
- pytest

## Project Structure

```text
Python_Capstone_Expense_Tracker/
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
├── instance/
├── static/
│   └── style.css
├── templates/
│   └── index.html
└── tests/
    └── test_app.py
```

## Installation

1. Clone the repository.
2. Open the project in VS Code.
3. Create a virtual environment.

```bash
python -m venv .venv
```

4. Activate the environment.

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

5. Install dependencies.

```bash
python -m pip install -r requirements.txt
```

6. Run the application.

```bash
python app.py
```

7. Open the application in your browser.

```text
http://127.0.0.1:5000/
```

## Run Tests

```bash
python -m pytest -v
```

## Production Deployment

Set a secure SECRET_KEY environment variable and use Gunicorn:

```bash
gunicorn app:app
```

## Author

BCA Python Capstone Project
