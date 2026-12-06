import pytest

import app as app_module
from booking_service import BookingService
from datetime import date, timedelta

DATE = (date.today() + timedelta(days=1)).isoformat()


@pytest.fixture
def client(monkeypatch):
    # Fresh, empty service for every test so tests do not affect each other.
    monkeypatch.setattr(app_module, "service", BookingService())
    app_module.app.config["TESTING"] = True
    return app_module.app.test_client()


def booking_payload(**overrides):
    data = {
        "resource_id": "R1",
        "user_name": "Ali",
        "role": "Student",
        "date": DATE,
        "start_hour": 10,
        "duration": 1,
        "purpose": "Study",
    }
    data.update(overrides)
    return data


def test_get_resources(client):
    res = client.get("/api/resources", query_string={"category": "Lab PC"})
    assert res.status_code == 200
    assert [r["id"] for r in res.get_json()] == ["PC1", "PC2"]


def test_create_booking_returns_201(client):
    res = client.post("/api/bookings", json=booking_payload())
    assert res.status_code == 201
    assert res.get_json()["booking"]["resource_id"] == "R1"


def test_conflicting_booking_returns_400(client):
    client.post("/api/bookings", json=booking_payload())
    res = client.post("/api/bookings", json=booking_payload(user_name="Mona"))
    assert res.status_code == 400
    assert "conflict" in res.get_json()["message"]


def test_student_cannot_block_slot_via_api(client):
    res = client.post("/api/bookings", json=booking_payload(is_blocked=True))
    assert res.status_code == 400


def test_list_bookings_by_date(client):
    client.post("/api/bookings", json=booking_payload())
    res = client.get(f"/api/bookings?date={DATE}")
    assert len(res.get_json()) == 1


def test_cancel_booking(client):
    booking_id = client.post("/api/bookings", json=booking_payload()).get_json()["booking"]["id"]
    res = client.delete(f"/api/bookings/{booking_id}?user_name=Ali&role=Student")
    assert res.status_code == 200
    assert client.get("/api/bookings").get_json() == []


def test_home_page_loads(client):
    res = client.get("/")
    assert res.status_code == 200
    assert b"Lab &amp; Room Booking System" in res.data


def test_my_bookings_api_returns_only_that_user(client):
    future = "2099-01-01"
    client.post("/api/bookings", json=booking_payload(date=future))
    client.post("/api/bookings", json=booking_payload(date=future, user_name="Mona", resource_id="R2"))
    res = client.get("/api/my-bookings", query_string={"user_name": "Ali"})
    assert res.status_code == 200
    assert [b["user_name"] for b in res.get_json()] == ["Ali"]


def test_my_bookings_api_requires_a_name(client):
    assert client.get("/api/my-bookings").status_code == 400


def test_my_bookings_page_loads(client):
    res = client.get("/my-bookings")
    assert res.status_code == 200
    assert b"My bookings" in res.data
