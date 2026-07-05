def test_create_interview_unauthorized(client):
    resp = client.post("/api/interviews/create", json={"title": "Test"})
    assert resp.status_code == 401

def test_create_interview_minimal(client, auth_headers):
    resp = client.post("/api/interviews/create", json={
        "title": "Test Interview", "type": "technical",
    }, headers=auth_headers)
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["title"] == "Test Interview"
    assert data["interview_type"] == "technical"

def test_create_interview_full(client, auth_headers):
    resp = client.post("/api/interviews/create", json={
        "title": "Senior Engineer", "type": "technical",
        "role": "Software Engineer", "company": "Google", "difficulty": "hard",
    }, headers=auth_headers)
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["role"] == "Software Engineer"
    assert data["difficulty"] == "hard"

def test_create_interview_empty_body(client, auth_headers):
    resp = client.post("/api/interviews/create", json={}, headers=auth_headers)
    assert resp.status_code == 400

def test_list_interviews_empty(client, auth_headers):
    resp = client.get("/interviews/api/list", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.get_json() == []

def test_list_interviews_after_create(client, auth_headers):
    client.post("/api/interviews/create", json={"title": "I1", "type": "technical"}, headers=auth_headers)
    client.post("/api/interviews/create", json={"title": "I2", "type": "behavioral"}, headers=auth_headers)
    resp = client.get("/interviews/api/list", headers=auth_headers)
    assert resp.status_code == 200
    assert len(resp.get_json()) == 2

def test_get_interview_detail(client, auth_headers):
    create = client.post("/api/interviews/create", json={"title": "Detail", "type": "technical"}, headers=auth_headers)
    iid = create.get_json()["id"]
    resp = client.get(f"/interviews/api/{iid}", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.get_json()["title"] == "Detail"

def test_get_interview_detail_other_user(client, auth_headers):
    create = client.post("/api/interviews/create", json={"title": "Private", "type": "technical"}, headers=auth_headers)
    iid = create.get_json()["id"]
    resp = client.get(f"/interviews/api/{iid}")
    assert resp.status_code == 401

def test_get_interview_404(client, auth_headers):
    resp = client.get("/interviews/api/99999", headers=auth_headers)
    assert resp.status_code == 404

def test_get_interview_questions_no_questions(client, auth_headers):
    create = client.post("/api/interviews/create", json={"title": "No Qs", "type": "technical"}, headers=auth_headers)
    iid = create.get_json()["id"]
    resp = client.get(f"/interviews/api/{iid}/questions", headers=auth_headers)
    assert resp.status_code == 200

def test_submit_answer_unauthorized(client):
    resp = client.post("/api/interviews/1/answer", json={})
    assert resp.status_code == 401

def test_submit_answer_invalid_question(client, auth_headers):
    resp = client.post("/api/interviews/1/answer", json={"question_id": 999, "answer_text": "test"}, headers=auth_headers)
    assert resp.status_code == 400
