import json
from datetime import UTC, datetime

from app.core.database import db
from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, String, Text


class LearningPath(db.Model):
    __tablename__ = "learning_paths"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    report_id = Column(Integer, ForeignKey("reports.id"), nullable=True)
    title = Column(String(500), nullable=False)
    description = Column(Text, nullable=True)
    topics_json = Column(Text, nullable=True)
    duration_days = Column(Integer, default=30)
    difficulty = Column(String(20), default="intermediate")
    progress = Column(Float, default=0.0)
    status = Column(String(20), default="active")
    created_at = Column(DateTime, default=lambda: datetime.now(UTC))
    updated_at = Column(DateTime, default=lambda: datetime.now(UTC), onupdate=lambda: datetime.now(UTC))
    deleted_at = Column(DateTime, nullable=True)

    def to_dict(self):
        return {
            "id": self.id, "user_id": self.user_id, "report_id": self.report_id,
            "title": self.title, "description": self.description,
            "topics": json.loads(self.topics_json) if self.topics_json else [],
            "duration_days": self.duration_days, "difficulty": self.difficulty,
            "progress": self.progress, "status": self.status,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }


class Resource(db.Model):
    __tablename__ = "learning_resources"

    id = Column(Integer, primary_key=True)
    path_id = Column(Integer, ForeignKey("learning_paths.id"), nullable=False, index=True)
    title = Column(String(500), nullable=False)
    url = Column(String(1000), nullable=True)
    resource_type = Column(String(50), default="article")
    description = Column(Text, nullable=True)
    order = Column(Integer, default=0)
    completed = Column(Integer, default=0)
    created_at = Column(DateTime, default=lambda: datetime.now(UTC))

    def to_dict(self):
        return {
            "id": self.id, "path_id": self.path_id, "title": self.title,
            "url": self.url, "resource_type": self.resource_type,
            "description": self.description, "order": self.order,
            "completed": self.completed,
        }


class UserProgress(db.Model):
    __tablename__ = "user_progress"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    resource_id = Column(Integer, ForeignKey("learning_resources.id"), nullable=False)
    completed_at = Column(DateTime, default=lambda: datetime.now(UTC))
    notes = Column(Text, nullable=True)
