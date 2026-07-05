import uuid
from datetime import UTC, datetime

from sqlalchemy import Column, DateTime, String


class TimestampMixin:
    created_at = Column(DateTime, default=lambda: datetime.now(UTC), nullable=False)
    updated_at = Column(
        DateTime,
        default=lambda: datetime.now(UTC),
        onupdate=lambda: datetime.now(UTC),
        nullable=False,
    )


class SoftDeleteMixin:
    deleted_at = Column(DateTime, nullable=True, default=None)

    @property
    def is_deleted(self) -> bool:
        return self.deleted_at is not None

    def restore(self) -> None:
        self.deleted_at = None


class UUIDMixin:
    uuid = Column(String(36), unique=True, nullable=False, default=lambda: str(uuid.uuid4()))
