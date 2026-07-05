def test_notifications_list(client, auth_headers):
    resp = client.get("/notifications/api/list", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.get_json() == []

def test_notifications_unread_count(client, auth_headers):
    resp = client.get("/notifications/api/unread", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.get_json()["count"] == 0

def test_notifications_unauthorized(client):
    resp = client.get("/notifications/api/list")
    assert resp.status_code == 401

def test_mark_all_read(client, auth_headers):
    resp = client.post("/notifications/api/read-all", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.get_json()["success"] is True
