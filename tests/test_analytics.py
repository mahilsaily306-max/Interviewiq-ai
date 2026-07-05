def test_analytics_endpoint(client, auth_headers):
    resp = client.get("/api/analytics", headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["total_interviews"] == 0
    assert data["completed_interviews"] == 0

def test_analytics_unauthorized(client):
    resp = client.get("/api/analytics")
    assert resp.status_code == 401
