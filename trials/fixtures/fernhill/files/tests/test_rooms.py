def test_create_room(client):
    response = client.post("/api/rooms", json={"name": "Oak", "capacity": 6, "hourly_rate_cents": 2400})
    assert response.status_code == 201
    assert response.json()["name"] == "Oak"


def test_list_rooms(client):
    response = client.get("/api/rooms")
    assert response.status_code == 200
    assert [r["name"] for r in response.json()] == ["Oak"]


def test_search_rooms(client):
    response = client.get("/api/rooms/search", params={"q": "Oa"})
    assert response.status_code == 200
    assert response.json()[0]["name"] == "Oak"
