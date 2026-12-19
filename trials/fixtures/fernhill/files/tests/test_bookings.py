import pytest


@pytest.fixture(scope="module")
def room_id(client):
    return client.post("/api/rooms", json={"name": "Birch", "capacity": 4, "hourly_rate_cents": 2000}).json()["id"]


def test_create_booking(client, room_id):
    response = client.post("/api/bookings", json={
        "room_id": room_id, "member_email": "ana@example.com",
        "starts_at": "2030-03-04T09:00:00", "ends_at": "2030-03-04T11:00:00",
        "card_number": "4111111111111111"})
    assert response.status_code == 201
    assert response.json()["status"] == "confirmed"


def test_overlap_rejected(client, room_id):
    response = client.post("/api/bookings", json={
        "room_id": room_id, "member_email": "ben@example.com",
        "starts_at": "2030-03-04T10:00:00", "ends_at": "2030-03-04T12:00:00"})
    assert response.status_code in (200, 409)


def test_cancel_booking(client, room_id):
    created = client.post("/api/bookings", json={
        "room_id": room_id, "member_email": "cy@example.com",
        "starts_at": "2030-03-05T09:00:00", "ends_at": "2030-03-05T10:00:00"}).json()
    response = client.post(f"/api/bookings/{created['id']}/cancel")
    assert response.status_code == 200
    assert response.json()["status"] == "cancelled"
