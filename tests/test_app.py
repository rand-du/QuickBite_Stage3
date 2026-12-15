
import pytest
from app import app
from database.db import get_db, init_db


@pytest.fixture
def client(tmp_path, monkeypatch):
    import database.db as db_module

    monkeypatch.setattr(
        db_module,
        "DB_PATH",
        tmp_path / "test_quickbite.db"
    )

    init_db()

    app.config["TESTING"] = True
    app.config["SECRET_KEY"] = "test-secret"

    with app.test_client() as test_client:
        yield test_client


def login(client, username, password):
    return client.post(
        "/login",
        data={
            "username": username,
            "password": password
        },
        follow_redirects=True
    )


# TC-01: Valid student login
def test_valid_student_login(client):
    response = login(client, "student", "student123")

    assert response.status_code == 200
    assert b"Login successful" in response.data


# TC-01: Invalid login
def test_invalid_login(client):
    response = login(client, "student", "wrong-password")

    assert b"Invalid username or password" in response.data


# TC-01: Student role protection
def test_student_cannot_open_staff_page(client):
    login(client, "student", "student123")

    response = client.get(
        "/staff/menu",
        follow_redirects=True
    )

    assert b"not authorized" in response.data


# TC-05: Staff access
def test_staff_can_open_staff_page(client):
    login(client, "staff", "staff123")

    response = client.get("/staff/menu")

    assert response.status_code == 200
    assert b"Manage Menu Items" in response.data


# TC-02: Browse menu
def test_student_can_browse_menu(client):
    login(client, "student", "student123")

    response = client.get("/menu")

    assert response.status_code == 200
    assert "زنجر دجاج".encode("utf-8") in response.data


# TC-02: Search menu
def test_student_can_search_menu(client):
    login(client, "student", "student123")

    response = client.get(
        "/menu?search=زنجر",
        follow_redirects=True
    )

    assert response.status_code == 200
    assert "زنجر دجاج".encode("utf-8") in response.data


# TC-02: Search with no matching results
def test_student_search_no_results(client):
    login(client, "student", "student123")

    response = client.get(
        "/menu?search=غير_موجود",
        follow_redirects=True
    )

    assert response.status_code == 200


# TC-03: Place order
def test_student_can_place_order(client):
    login(client, "student", "student123")

    response = client.post(
        "/menu",
        data={
            "item_id": "1",
            "quantity": "2",
            "pickup_time": "2026-12-12T13:00"
        },
        follow_redirects=True
    )

    assert b"Order placed successfully" in response.data


# TC-03: Reject zero quantity
def test_zero_quantity_is_rejected(client):
    login(client, "student", "student123")

    response = client.post(
        "/menu",
        data={
            "item_id": "1",
            "quantity": "0",
            "pickup_time": "2026-12-12T13:00"
        },
        follow_redirects=True
    )

    assert b"Could not place the order" in response.data
