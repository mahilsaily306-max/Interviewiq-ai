def test_reports_list_empty(client, auth_headers):
    resp = client.get("/reports/api/list", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.get_json() == []

def test_reports_list_unauthorized(client):
    resp = client.get("/reports/api/list")
    assert resp.status_code == 401

def test_report_detail_404(client, auth_headers):
    resp = client.get("/reports/api/99999", headers=auth_headers)
    assert resp.status_code == 404
