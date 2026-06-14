from fastapi.testclient import TestClient
import random
from datetime import date, timedelta

from app.main import app

client = TestClient(app)

def random_username():
    return f"pytest_user_{random.randint(10000, 99999)}"

def test_root():
    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "status": "ok"
    }

def test_register():
    response = client.post(
        "/auth/register",
        json={
            "username": "pytest_user",
            "password": "123456",
            "role": "employee"
        }
    )

    assert response.status_code == 200

def test_login():
    response = client.post(
        "/auth/login",
        data={
            "username": "pytest_user",
            "password": "123456"
        }
    )

    assert response.status_code == 200

    token = response.json()

    assert "access_token" in token

def test_me():
    login = client.post(
        "/auth/login",
        data={
            "username": "pytest_user",
            "password": "123456"
        }
    )

    token = login.json()["access_token"]

    response = client.get(
        "/users/me",
        headers={
            "Authorization":
            f"Bearer {token}"
        }
    )

    assert response.status_code == 200

def test_create_timeslot():
    login = client.post(
        "/auth/login",
        data={
            "username": "admin",
            "password": "admin"
        }
    )

    token = login.json()["access_token"]

    response = client.post(
        "/timeslots",
        json={
            "start_time": "09:00",
            "end_time": "11:00"
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200

def test_create_booking():
    username = random_username()

    client.post(
        "/auth/register",
        json={
            "username": username,
            "password": "123456",
            "role": "employee"
        }
    )

    login = client.post(
        "/auth/login",
        data={
            "username": username,
            "password": "123456"
        }
    )

    token = login.json()["access_token"]

    booking_date = (
        date.today()
        + timedelta(days=random.randint(100, 1000))
    ).isoformat()

    response = client.post(
        "/bookings",
        json={
            "room_id": 1,
            "timeslot_id": 1,
            "booking_date": booking_date
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200

def test_double_booking_forbidden():
    login = client.post(
        "/auth/login",
        data={
            "username": "pytest_user",
            "password": "123456"
        }
    )

    token = login.json()["access_token"]

    response = client.post(
        "/bookings",
        json={
            "room_id": 1,
            "timeslot_id": 1,
            "booking_date": "2026-12-01"
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 400

def test_availability():
    response = client.get(
        "/availability?date=2026-12-01"
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)