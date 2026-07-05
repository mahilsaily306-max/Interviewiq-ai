def test_register(client):
    resp = client.post("/auth/api/register", json={
        "email": "new@test.com", "username": "newuser",
        "password": "password123", "full_name": "New User",
    })
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["user"]["email"] == "new@test.com"

def test_register_duplicate_email(client):
    client.post("/auth/api/register", json={
        "email": "dup@test.com", "username": "user1", "password": "password123",
    })
    resp = client.post("/auth/api/register", json={
        "email": "dup@test.com", "username": "user2", "password": "password123",
    })
    assert resp.status_code == 400

def test_register_duplicate_username(client):
    client.post("/auth/api/register", json={
        "email": "a@test.com", "username": "sameuser", "password": "password123",
    })
    resp = client.post("/auth/api/register", json={
        "email": "b@test.com", "username": "sameuser", "password": "password123",
    })
    assert resp.status_code == 400

def test_register_empty_request(client):
    resp = client.post("/auth/api/register", json={})
    assert resp.status_code == 400

def test_login_success(client):
    client.post("/auth/api/register", json={
        "email": "login@test.com", "username": "loginuser", "password": "password123",
    })
    resp = client.post("/auth/api/login", json={
        "email": "login@test.com", "password": "password123",
    })
    assert resp.status_code == 200
    assert "token" in resp.get_json()

def test_login_failure(client):
    resp = client.post("/auth/api/login", json={
        "email": "nonexist@test.com", "password": "wrong",
    })
    assert resp.status_code == 401

def test_login_wrong_password(client):
    client.post("/auth/api/register", json={
        "email": "wp@test.com", "username": "wpuser", "password": "correct",
    })
    resp = client.post("/auth/api/login", json={
        "email": "wp@test.com", "password": "wrong",
    })
    assert resp.status_code == 401

def test_login_empty_body(client):
    resp = client.post("/auth/api/login", json={})
    assert resp.status_code == 400

def test_profile_endpoint(client, auth_headers):
    resp = client.get("/auth/api/me", headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["email"] == "test@test.com"

def test_profile_unauthorized(client):
    resp = client.get("/auth/api/me")
    assert resp.status_code == 401
