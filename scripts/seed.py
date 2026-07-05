"""Seed the database with initial data."""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backend"))

from app import create_app, db
from app.models.user import Role, User
from app.models.report import Analytics


def seed():
    app = create_app()
    with app.app_context():
        db.create_all()

        if not Role.query.first():
            roles = [
                Role(name="admin", description="Administrator"),
                Role(name="user", description="Regular user"),
            ]
            db.session.add_all(roles)
            db.session.commit()
            print("Roles created.")

        admin = User.query.filter_by(email="admin@interviewiq.ai").first()
        if not admin:
            admin = User(
                email="admin@interviewiq.ai",
                username="admin",
                full_name="Admin",
                is_admin=True,
                is_active=True,
            )
            admin.set_password("admin123")
            admin_role = Role.query.filter_by(name="admin").first()
            if admin_role:
                admin.role_id = admin_role.id
            db.session.add(admin)
            db.session.commit()
            print(f"Admin user created (admin@interviewiq.ai / admin123)")

        print("Seed complete.")


if __name__ == "__main__":
    seed()
