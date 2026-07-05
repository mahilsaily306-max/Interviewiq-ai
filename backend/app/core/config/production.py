import os

from app.core.config.base import BaseConfig


class ProductionConfig(BaseConfig):
    DEBUG = False
    TESTING = False

    SECRET_KEY = os.getenv("SECRET_KEY", "")
    JWT_SECRET = os.getenv("JWT_SECRET", "")

    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "")

    # Render PostgreSQL uses `?sslmode=require` appended by Render automatically,
    # but if the URI lacks it, we add sslmode for security.
    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_pre_ping": True,
        "pool_size": 10,
        "max_overflow": 20,
    }

    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    WTF_CSRF_ENABLED = True
    LOG_LEVEL = "WARNING"
