from datetime import UTC, datetime

from app.core.database import db
from app.core.security import SecurityManager
from app.modules.auth.interfaces import IAuthService
from app.modules.auth.lockout import is_account_locked, record_failed_attempt, reset_attempts
from app.modules.auth.models import User
from app.modules.auth.repository import UserRepository
from app.modules.auth.schemas import AuthResponse, UserProfile


class AuthService(IAuthService):
    def __init__(self) -> None:
        self.repo = UserRepository()

    def register(self, email: str, username: str, password: str, full_name: str = "") -> dict:
        if self.repo.email_exists(email):
            msg = "Email already registered"
            raise ValueError(msg)
        if self.repo.username_exists(username):
            msg = "Username already taken"
            raise ValueError(msg)

        user = self.repo.create(email, username, password, full_name)
        db.session.commit()

        try:
            from app.services.email_service import send_welcome_email
            send_welcome_email(user)
        except Exception:
            import logging
            logging.getLogger(__name__).exception("Failed to send welcome email")

        try:
            from app.modules.audit.service import log_action
            log_action(user.id, "user.register", detail=f"Registered user {username}")
        except Exception:
            pass

        token = SecurityManager.create_jwt(user.id)
        return AuthResponse(user=UserProfile.from_model(user), token=token).to_dict()

    def login(self, email: str, password: str) -> dict:
        user = self.repo.get_by_email(email)
        if not user:
            try:
                from app.modules.audit.service import log_action
                log_action(None, "user.login_failed", detail=f"No user found for {email}")
            except Exception:
                pass
            msg = "Invalid email or password"
            raise ValueError(msg)

        if is_account_locked(user):
            msg = "Account is locked due to too many failed attempts. Try again later."
            raise ValueError(msg)

        if not user.verify_password(password):
            record_failed_attempt(user)
            db.session.commit()
            try:
                from app.modules.audit.service import log_action
                log_action(user.id, "user.login_failed", detail="Invalid password")
            except Exception:
                pass
            msg = "Invalid email or password"
            raise ValueError(msg)

        if not user.is_active:
            msg = "Account is deactivated"
            raise ValueError(msg)

        reset_attempts(user)
        user.last_login_at = datetime.now(UTC)
        db.session.commit()

        try:
            from app.modules.audit.service import log_action
            log_action(user.id, "user.login")
        except Exception:
            pass

        token = SecurityManager.create_jwt(user.id)
        return AuthResponse(user=UserProfile.from_model(user), token=token).to_dict()

    def get_profile(self, user_id: int) -> User:
        user = self.repo.get_by_id(user_id)
        if not user:
            msg = "User not found"
            raise ValueError(msg)
        return user

    def update_profile(self, user_id: int, **kwargs) -> User:
        user = self.repo.get_by_id(user_id)
        if not user:
            msg = "User not found"
            raise ValueError(msg)
        allowed = {"full_name", "bio", "username"}
        for key, value in kwargs.items():
            if key in allowed and value:
                setattr(user, key, value)
        db.session.commit()
        return user
