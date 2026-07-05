import os
import pytest
from app import create_app
from app.core.database import db
from app.modules.auth.models import Role, User


@pytest.fixture
def app():
    upload_dir = os.path.join(os.path.dirname(__file__), "..", "backend", "uploads")
    os.makedirs(upload_dir, exist_ok=True)
    app = create_app("testing")
    app.config["UPLOAD_FOLDER"] = upload_dir
    with app.app_context():
        db.create_all()
        if not Role.query.first():
            db.session.add_all([
                Role(name="admin", description="Admin"),
                Role(name="user", description="User"),
            ])
            db.session.commit()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def auth_headers(client):
    user = User(email="test@test.com", username="testuser", full_name="Test")
    user.set_password("password123")
    user_role = Role.query.filter_by(name="user").first()
    if user_role:
        user.role_id = user_role.id
    db.session.add(user)
    db.session.commit()

    resp = client.post("/auth/api/login", json={
        "email": "test@test.com",
        "password": "password123",
    })
    token = resp.get_json().get("token")
    return {"Authorization": f"Bearer {token}"}
