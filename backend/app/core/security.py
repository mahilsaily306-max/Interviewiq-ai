from datetime import UTC, datetime, timedelta

import bcrypt
import jwt
from flask import current_app


class SecurityManager:
    @staticmethod
    def hash_password(password: str) -> str:
        return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

    @staticmethod
    def check_password(password: str, hashed: str) -> bool:
        return bcrypt.checkpw(password.encode(), hashed.encode())

    @staticmethod
    def create_jwt(user_id: int) -> str:
        payload = {
            "sub": str(user_id),
            "iat": datetime.now(UTC),
            "exp": datetime.now(UTC) + timedelta(days=7),
        }
        return jwt.encode(payload, current_app.config["JWT_SECRET"], algorithm="HS256")

    @staticmethod
    def decode_jwt(token: str) -> dict | None:
        try:
            return jwt.decode(
                token, current_app.config["JWT_SECRET"], algorithms=["HS256"],
            )
        except jwt.PyJWTError:
            return None
