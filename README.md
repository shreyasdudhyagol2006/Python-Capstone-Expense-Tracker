# SpendWise PRO – Expense Tracker

SpendWise PRO is a Flask and SQLite expense tracker with a responsive dashboard.

## Features
- Add, edit and delete expenses
- Dashboard totals, current-month total, transaction count and average
- Category spending chart
- Search transactions by name
- Filter by category and sort by date or amount
- Export transactions to CSV
- Monthly budget planner saved in the browser
- Dark and light themes
- SQLite database storage

## Architecture

- `app.py` handles Flask routes, validates submitted expenses, calculates dashboard summaries, and generates CSV exports.
- `database.py` contains the SQLite queries and writes used by the app.
- `templates/index.html` renders the dashboard and forms; `static/style.css` provides responsive styling.
- The browser sends expense requests to Flask, which validates the input and uses `database.py` to read or update `instance/expenses.db`. The resulting records and summaries are rendered back into the dashboard.
- The monthly budget and theme preference are stored in the browser's local storage.

## Project structure
```text
SpendWise_PRO/
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
├── instance/              # created automatically; database is stored here
├── static/
│   └── style.css
├── templates/
│   └── index.html
└── tests/
    └── test_app.py
```

## Run locally (Windows / VS Code)
1. Open this project folder in VS Code.
2. Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
3. Install packages:
   ```powershell
   python -m pip install -r requirements.txt
   ```
4. Start the app:
   ```powershell
   python app.py
   ```
5. Open http://127.0.0.1:5000 in your browser.

## Run tests
```powershell
python -m pytest -v
```

## Deployment
For a production deployment, configure a strong `SECRET_KEY` environment variable and use:
```bash
gunicorn app:app
```
Do not commit `.env`, the virtual environment, logs, or the local SQLite database.

## Database schema

The app creates the SQLite database and `expenses` table automatically:

| Column | Type |
|---|---|
| `id` | `INTEGER PRIMARY KEY AUTOINCREMENT` |
| `title` | `TEXT NOT NULL` |
| `amount` | `REAL NOT NULL` |
| `category` | `TEXT NOT NULL` |
| `expense_date` | `TEXT NOT NULL` |

## Notes
- The database file is created automatically at `instance/expenses.db`.
- The monthly budget and theme preference are stored in the browser's local storage, not in SQLite.
- Chart.js and Google Fonts are loaded from external CDNs, so those visual elements need an internet connection.
