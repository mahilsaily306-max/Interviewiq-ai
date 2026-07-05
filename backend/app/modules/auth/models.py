import uuid
from datetime import UTC, datetime

from app.core.database import db
from app.core.security import SecurityManager
from flask_login import UserMixin
from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship


class Role(db.Model):
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True)
    name = Column(String(50), unique=True, nullable=False)
    description = Column(Text)
    users = relationship("User", backref="role", lazy="dynamic")


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    uuid = Column(String(36), unique=True, nullable=False, default=lambda: str(uuid.uuid4()))
    email = Column(String(255), unique=True, nullable=False, index=True)
    username = Column(String(100), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    full_name = Column(String(255))
    bio = Column(Text)
    avatar_url = Column(String(500))
    role_id = Column(Integer, ForeignKey("roles.id"), default=2)
    is_active = Column(Boolean, default=True)
    is_admin = Column(Boolean, default=False)
    email_verified_at = Column(DateTime, nullable=True)
    last_login_at = Column(DateTime, nullable=True)
    failed_login_attempts = Column(Integer, default=0)
    locked_until = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(UTC))
    updated_at = Column(DateTime, default=lambda: datetime.now(UTC), onupdate=lambda: datetime.now(UTC))
    deleted_at = Column(DateTime, nullable=True)

    resumes = relationship("Resume", backref="user", lazy="dynamic")
    interviews = relationship("Interview", backref="user", lazy="dynamic")
    reports = relationship("Report", backref="user", lazy="dynamic")

    def set_password(self, password: str) -> None:
        self.password_hash = SecurityManager.hash_password(password)

    def verify_password(self, password: str) -> bool:
        return SecurityManager.check_password(password, self.password_hash)

    def get_id(self):
        return str(self.id)

    def to_dict(self):
        return {
            "id": self.id, "uuid": self.uuid, "email": self.email, "username": self.username,
            "full_name": self.full_name, "bio": self.bio, "avatar_url": self.avatar_url,
            "role": self.role.name if self.role else None, "is_admin": self.is_admin,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }

    def __repr__(self) -> str:
        return f"<User {self.email}>"


class LoginManager:
    _instance = None

    @classmethod
    def init(cls, app, login_manager):
        from app import login_manager as lm
        return lm
