from datetime import UTC, datetime

from app.core.database import db
from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Text


class Notification(db.Model):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True)
    uuid = Column(String(36), unique=True, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    type = Column(String(50), nullable=False)
    title = Column(String(500), nullable=False)
    message = Column(Text, nullable=True)
    link = Column(String(500), nullable=True)
    is_read = Column(Boolean, default=False)
    created_at = Column(DateTime, default=lambda: datetime.now(UTC))
    read_at = Column(DateTime, nullable=True)

    def to_dict(self):
        return {
            "id": self.id, "uuid": self.uuid, "user_id": self.user_id, "type": self.type,
            "title": self.title, "message": self.message, "link": self.link,
            "is_read": self.is_read,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }
