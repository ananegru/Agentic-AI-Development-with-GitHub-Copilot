def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_index_serves_web_ui(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "ParcelPilot" in response.text


def test_get_parcel_returns_events_in_order(client):
    response = client.get("/api/parcels/DF100000001NL")
    assert response.status_code == 200
    parcel = response.json()
    assert parcel["status"] == "delivered"
    statuses = [e["status"] for e in parcel["events"]]
    assert statuses == ["registered", "in_transit", "out_for_delivery", "delivered"]


def test_unknown_parcel_returns_404(client):
    response = client.get("/api/parcels/DF999999999NL")
    assert response.status_code == 404


def test_list_parcels_respects_limit(client):
    response = client.get("/api/parcels?limit=2")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_create_parcel(client):
    response = client.post(
        "/api/parcels",
        json={
            "recipient_name": "Noor Mulder",
            "destination_city": "Leiden",
            "postcode": "2311 EZ",
            "service": "express",
            "weight_kg": 2.5,
        },
    )
    assert response.status_code == 201
    parcel = response.json()
    assert parcel["tracking_id"].startswith("DF") and parcel["tracking_id"].endswith("NL")
    assert parcel["status"] == "registered"
    assert len(parcel["events"]) == 1


def test_create_parcel_rejects_invalid_postcode(client):
    response = client.post(
        "/api/parcels",
        json={
            "recipient_name": "Noor Mulder",
            "destination_city": "Leiden",
            "postcode": "not-a-postcode",
            "weight_kg": 2.5,
        },
    )
    assert response.status_code == 422


def test_add_event_updates_status(client):
    response = client.post(
        "/api/parcels/DF100000003NL/events",
        json={"status": "out_for_delivery", "location": "Depot Utrecht", "description": "On van"},
    )
    assert response.status_code == 201
    parcel = response.json()
    assert parcel["status"] == "out_for_delivery"
    assert parcel["events"][-1]["location"] == "Depot Utrecht"


def test_search_parcels_by_recipient(client):
    response = client.get("/api/parcels/search", params={"recipient": "Jansen"})
    assert response.status_code == 200
    assert [p["tracking_id"] for p in response.json()] == ["DF100000002NL"]
