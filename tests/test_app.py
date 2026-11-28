import pytest
from app import app as flask_app
from database import init_db


@pytest.fixture()
def client(tmp_path):
    database_path = tmp_path / "test_expenses.db"
    flask_app.config.update(
        TESTING=True,
        SECRET_KEY="test-secret",
        DATABASE=str(database_path),
    )
    with flask_app.app_context():
        init_db()
    with flask_app.test_client() as test_client:
        yield test_client


def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"SpendWise" in response.data


def test_add_expense(client):
    response = client.post("/add", data={
        "title": "Lunch",
        "amount": "120",
        "category": "Food",
        "expense_date": "2026-11-28",
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"Lunch" in response.data


def test_edit_expense(client):
    client.post("/add", data={
        "title": "Lunch",
        "amount": "120",
        "category": "Food",
        "expense_date": "2026-11-28",
    })

    response = client.post("/edit/1", data={
        "title": "Dinner",
        "amount": "250",
        "category": "Food",
        "expense_date": "2026-11-28",
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"Dinner" in response.data
    assert b"Lunch" not in response.data


def test_delete_expense(client):
    client.post("/add", data={
        "title": "Lunch",
        "amount": "120",
        "category": "Food",
        "expense_date": "2026-11-28",
    })

    response = client.post("/delete/1", follow_redirects=True)

    assert response.status_code == 200
    assert b"Lunch" not in response.data


def test_invalid_amount_is_rejected(client):
    response = client.post("/add", data={
        "title": "Lunch",
        "amount": "-10",
        "category": "Food",
        "expense_date": "2026-11-28",
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"Amount must be greater than zero" in response.data


def test_csv_export(client):
    response = client.get("/export/csv")
    assert response.status_code == 200
    assert b"Expense Name" in response.data
