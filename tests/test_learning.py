def test_learning_roadmap_unauthorized(client):
    resp = client.post("/api/learning-roadmap", json={})
    assert resp.status_code == 401

def test_learning_roadmap_empty_strengths(client, auth_headers):
    resp = client.post("/api/learning-roadmap", json={
        "strengths": [], "weaknesses": [],
        "role": "Engineer", "days": 30,
    }, headers=auth_headers)
    assert resp.status_code == 500

def test_notification_service_create(app, client, auth_headers):
    from app.modules.notification.service import NotificationService
    from app.modules.auth.models import User
    from app.core.database import db
    with app.app_context():
        user = User.query.filter_by(email="test@test.com").first()
        svc = NotificationService()
        n = svc.notify(user_id=user.id, type="test", title="Test notification")
        assert n is not None
        assert n.title == "Test notification"
