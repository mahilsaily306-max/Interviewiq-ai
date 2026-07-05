from dataclasses import dataclass
from typing import Any


@dataclass
class AppConfig:
    debug: bool = False
    testing: bool = False
    database_url: str = "sqlite:///dev.db"
    secret_key: str = "change-me"
    jwt_secret: str = "change-me"
    ai_provider: str = "openai"
    upload_folder: str = "uploads"
    max_content_length: int = 10 * 1024 * 1024
    redis_url: str | None = None


@dataclass
class AIResponse:
    content: str
    model: str
    usage: dict | None = None
    raw: Any = None


@dataclass
class FileInfo:
    filename: str
    path: str
    size: int
    mime_type: str
