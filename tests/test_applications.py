def test_create_and_list(auth_client):
    r = auth_client.post("/applications/", json={"company": "Acme", "role": "Engineer"})
    assert r.status_code == 201
    assert r.json()["company"] == "Acme"

    r = auth_client.get("/applications/")
    assert len(r.json()) == 1

def test_update_status(auth_client):
    app_id = auth_client.post("/applications/", json={"company": "X", "role": "Dev"}).json()["id"]
    r = auth_client.patch(f"/applications/{app_id}", json={"status": "interviewing"})
    assert r.json()["status"] == "interviewing"

def test_delete(auth_client):
    app_id = auth_client.post("/applications/", json={"company": "Y", "role": "PM"}).json()["id"]
    auth_client.delete(f"/applications/{app_id}")
    r = auth_client.get(f"/applications/{app_id}")
    assert r.status_code == 404

def test_stats(auth_client):
    auth_client.post("/applications/", json={"company": "A", "role": "Dev", "status": "applied"})
    auth_client.post("/applications/", json={"company": "B", "role": "Dev", "status": "offer"})
    r = auth_client.get("/applications/stats/summary")
    assert r.json()["total"] == 2