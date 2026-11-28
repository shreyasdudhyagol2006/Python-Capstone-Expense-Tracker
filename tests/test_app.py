import pytest
from app import app
from database import init_db

@pytest.fixture
def client(tmp_path):
    app.config.update(
        TESTING=True,
        DATABASE=str(tmp_path / "test.db")
    )

    with app.app_context():
        init_db()

    with app.test_client() as client:
        yield client

def sample_expense():
    return {
        "title": "Lunch",
        "amount": "150",
        "category": "Food",
        "expense_date": "2026-11-28"
    }

def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200

def test_add_expense(client):
    response = client.post("/add", data=sample_expense())

    assert response.status_code == 302

    response = client.get("/")
    assert b"Lunch" in response.data

def test_edit_expense(client):
    client.post("/add", data=sample_expense())

    response = client.post(
        "/edit/1",
        data={
            "title": "Dinner",
            "amount": "200",
            "category": "Food",
            "expense_date": "2026-11-28"
        }
    )

    assert response.status_code == 302

    response = client.get("/")
    assert b"Dinner" in response.data

def test_delete_expense(client):
    client.post("/add", data=sample_expense())

    response = client.post("/delete/1")

    assert response.status_code == 302

    response = client.get("/")
    assert b"Lunch" not in response.data

def test_invalid_expense(client):
    response = client.post(
        "/add",
        data={
            "title": "",
            "amount": "-100",
            "category": "Food",
            "expense_date": "2026-11-28"
        }
    )

    assert response.status_code == 302

    response = client.get("/")
    assert b"All fields are required" in response.data