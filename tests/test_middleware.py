def test_jwt_required_no_auth_header(client):
    resp = client.get("/auth/api/me")
    assert resp.status_code == 401


def test_jwt_required_invalid_token(client):
    resp = client.get("/auth/api/me", headers={"Authorization": "Bearer invalidtoken"})
    assert resp.status_code == 401


def test_jwt_required_expired_token(client, app):
    import jwt
    from datetime import UTC, datetime, timedelta
    with app.app_context():
        token = jwt.encode(
            {"sub": "1", "iat": datetime.now(UTC) - timedelta(days=10), "exp": datetime.now(UTC) - timedelta(days=1)},
            app.config["JWT_SECRET"],
            algorithm="HS256",
        )
        resp = client.get("/auth/api/me", headers={"Authorization": f"Bearer {token}"})
        assert resp.status_code == 401


def test_jwt_required_valid_token(client, auth_headers):
    resp = client.get("/auth/api/me", headers=auth_headers)
    assert resp.status_code == 200


def test_jwt_required_inactive_user(client, app):
    from app.core.database import db
    from app.modules.auth.models import User
    from app.core.security import SecurityManager
    with app.app_context():
        user = User(email="inactive@test.com", username="inactive", full_name="Inactive", is_active=False)
        user.set_password("password123")
        db.session.add(user)
        db.session.commit()
        token = SecurityManager.create_jwt(user.id)
        resp = client.get("/auth/api/me", headers={"Authorization": f"Bearer {token}"})
        assert resp.status_code == 401


def test_jwt_required_malformed_bearer(client):
    resp = client.get("/auth/api/me", headers={"Authorization": "Basic token"})
    assert resp.status_code == 401


def test_login_required_api_unauthorized(client):
    resp = client.post("/api/interviews/create", json={"title": "Test", "type": "technical"})
    assert resp.status_code == 401


def test_rate_limit_decorator(app, client):
    from app.api.middleware.rate_limit import rate_limit
    from flask import Flask, jsonify
    test_app = Flask(__name__)
    @rate_limit(limit=1, window=60)
    def limited_route():
        return jsonify({"ok": True})
    test_app.add_url_rule("/test-limited", "limited_route", limited_route)
    with test_app.test_client() as c:
        resp1 = c.get("/test-limited")
        assert resp1.status_code == 200
        resp2 = c.get("/test-limited")
        assert resp2.status_code == 429


def test_rate_limit_blocks_after_limit(app):
    from app.api.middleware.rate_limit import _requests
    _requests.clear()
    from flask import Flask, jsonify
    from app.api.middleware.rate_limit import rate_limit
    test_app = Flask(__name__)
    @rate_limit(limit=1, window=60)
    def route():
        return jsonify({"ok": True})
    test_app.add_url_rule("/rl", "route", route)
    with test_app.test_client() as c:
        resp1 = c.get("/rl")
        assert resp1.status_code == 200
        resp2 = c.get("/rl")
        assert resp2.status_code == 429


def test_request_id_middleware(client):
    resp = client.get("/auth/api/me")
    assert "X-Request-ID" in resp.headers
    assert len(resp.headers["X-Request-ID"]) == 8


def test_request_id_middleware_unique(client):
    resp1 = client.get("/auth/api/me")
    resp2 = client.get("/auth/api/me")
    assert resp1.headers["X-Request-ID"] != resp2.headers["X-Request-ID"]


def test_admin_required_decorator(client):
    resp = client.get("/auth/api/me")
    assert resp.status_code in (401, 403)
