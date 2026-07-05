import os
from dataclasses import dataclass, field

from dotenv import load_dotenv

from app.core.config.development import DevelopmentConfig
from app.core.config.production import ProductionConfig
from app.core.config.testing import TestingConfig

load_dotenv()


@dataclass
class Settings:
    SECRET_KEY: str = field(default_factory=lambda: os.getenv("SECRET_KEY", "dev-secret-key"))
    JWT_SECRET: str = field(default_factory=lambda: os.getenv("JWT_SECRET", "dev-jwt-secret"))
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRY_DAYS: int = 7

    FLASK_ENV: str = field(default_factory=lambda: os.getenv("FLASK_ENV", "development"))
    DEBUG: bool = True
    TESTING: bool = False

    DATABASE_URL: str = field(default_factory=lambda: os.getenv("DATABASE_URL", "sqlite:///dev.db"))
    SQLALCHEMY_TRACK_MODIFICATIONS: bool = False

    REDIS_URL: str = field(default_factory=lambda: os.getenv("REDIS_URL", ""))

    AI_PROVIDER: str = field(default_factory=lambda: os.getenv("AI_PROVIDER", "openai"))
    OPENAI_API_KEY: str = field(default_factory=lambda: os.getenv("OPENAI_API_KEY", ""))
    OPENAI_MODEL: str = "gpt-4o"
    GEMINI_API_KEY: str = field(default_factory=lambda: os.getenv("GEMINI_API_KEY", ""))
    GEMINI_MODEL: str = "gemini-2.0-flash"
    OPENROUTER_API_KEY: str = field(default_factory=lambda: os.getenv("OPENROUTER_API_KEY", ""))
    OPENROUTER_MODEL: str = field(default_factory=lambda: os.getenv("OPENROUTER_MODEL", "openai/gpt-4o"))

    UPLOAD_FOLDER: str = field(default_factory=lambda: os.getenv("UPLOAD_FOLDER", "uploads"))
    MAX_CONTENT_LENGTH: int = field(default_factory=lambda: int(os.getenv("MAX_CONTENT_LENGTH", "10485760")))
    ALLOWED_EXTENSIONS: set = field(default_factory=lambda: {"pdf", "docx", "txt"})

    WTF_CSRF_ENABLED: bool = True
    CORS_ORIGINS: list = field(default_factory=lambda: ["*"])
    LOG_LEVEL: str = field(default_factory=lambda: os.getenv("LOG_LEVEL", "INFO"))
    RATE_LIMIT_DEFAULT: str = "100/hour"

    @property
    def is_dev(self): return self.FLASK_ENV == "development"

    @property
    def is_prod(self): return self.FLASK_ENV == "production"


settings = Settings()

config = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "testing": TestingConfig,
    "default": DevelopmentConfig,
}
