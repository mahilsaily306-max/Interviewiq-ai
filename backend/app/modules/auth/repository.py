from app.core.database import db
from app.modules.auth.models import Role, User


class UserRepository:
    model = User

    @classmethod
    def get_by_id(cls, uid: int) -> User | None:
        return cls.model.query.get(uid)

    @classmethod
    def get_by_email(cls, email: str) -> User | None:
        return cls.model.query.filter_by(email=email).first()

    @classmethod
    def get_by_username(cls, username: str) -> User | None:
        return cls.model.query.filter_by(username=username).first()

    @classmethod
    def email_exists(cls, email: str) -> bool:
        return cls.model.query.filter_by(email=email).count() > 0

    @classmethod
    def username_exists(cls, username: str) -> bool:
        return cls.model.query.filter_by(username=username).count() > 0

    @classmethod
    def create(cls, email: str, username: str, password: str, full_name: str = "") -> User:
        user = User(email=email, username=username, full_name=full_name)
        user.set_password(password)
        role = Role.query.filter_by(name="user").first()
        if role:
            user.role_id = role.id
        db.session.add(user)
        db.session.flush()
        return user
