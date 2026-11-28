
import pytest

from app import app as flask_app
from database import init_db


@pytest.fixture
def client(tmp_path):
    test_database = str(tmp_path / "test_expenses.db")

    flask_app.config.update(
        TESTING=True,
        SECRET_KEY="test-secret",
        DATABASE=test_database
    )

    # Create the expenses table in the temporary test database
    init_db(test_database)

    with flask_app.test_client() as client:
        yield client


def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200


def test_add_expense(client):
    response = client.post("/add", data={
        "title": "Lunch",
        "amount": "150",
        "category": "Food",
        "expense_date": "2026-11-28"
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"Lunch" in response.data


def test_invalid_expense(client):
    response = client.post("/add", data={
        "title": "",
        "amount": "-100",
        "category": "Food",
        "expense_date": "2026-11-28"
    }, follow_redirects=True)

    assert response.status_code == 200


def test_export_csv(client):
    client.post("/add", data={
        "title": "Books",
        "amount": "500",
        "category": "Education",
        "expense_date": "2026-11-28"
    })

    response = client.get("/export/csv")

    assert response.status_code == 200
    assert b"Books" in response.data


def test_edit_expense(client):
    client.post("/add", data={
        "title": "Lunch",
        "amount": "150",
        "category": "Food",
        "expense_date": "2026-11-28"
    })

    response = client.post("/edit/1", data={
        "title": "Dinner",
        "amount": "250",
        "category": "Food",
        "expense_date": "2026-11-28"
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"Dinner" in response.data


def test_delete_expense(client):
    client.post("/add", data={
        "title": "Lunch",
        "amount": "150",
        "category": "Food",
        "expense_date": "2026-11-28"
    })

    response = client.post("/delete/1", follow_redirects=True)

    assert response.status_code == 200
    assert b"Lunch" not in response.data
