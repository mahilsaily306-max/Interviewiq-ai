import uuid
from datetime import UTC, datetime

from app.core.database import db
from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, String, Text


class Report(db.Model):
    __tablename__ = "reports"

    id = Column(Integer, primary_key=True)
    uuid = Column(String(36), unique=True, nullable=False, default=lambda: str(uuid.uuid4()))
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    interview_id = Column(Integer, ForeignKey("interviews.id"), nullable=True)
    title = Column(String(500), nullable=False)
    summary = Column(Text, nullable=True)
    overall_score = Column(Float, nullable=True)
    strengths = Column(Text, nullable=True)
    weaknesses = Column(Text, nullable=True)
    recommendations = Column(Text, nullable=True)
    learning_roadmap = Column(Text, nullable=True)
    report_type = Column(String(50), default="interview")
    created_at = Column(DateTime, default=lambda: datetime.now(UTC))
    updated_at = Column(DateTime, default=lambda: datetime.now(UTC), onupdate=lambda: datetime.now(UTC))
    deleted_at = Column(DateTime, nullable=True)

    def to_dict(self):
        import json
        return {
            "id": self.id, "uuid": self.uuid, "user_id": self.user_id, "interview_id": self.interview_id,
            "title": self.title, "summary": self.summary, "overall_score": self.overall_score,
            "strengths": json.loads(self.strengths) if self.strengths else None,
            "weaknesses": json.loads(self.weaknesses) if self.weaknesses else None,
            "recommendations": json.loads(self.recommendations) if self.recommendations else None,
            "learning_roadmap": json.loads(self.learning_roadmap) if self.learning_roadmap else None,
            "report_type": self.report_type,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }


class Analytics(db.Model):
    __tablename__ = "analytics"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    total_interviews = Column(Integer, default=0)
    completed_interviews = Column(Integer, default=0)
    average_score = Column(Float, default=0.0)
    total_practice_time = Column(Integer, default=0)
    strongest_category = Column(String(100), nullable=True)
    weakest_category = Column(String(100), nullable=True)
    score_history = Column(Text, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(UTC))
    updated_at = Column(DateTime, default=lambda: datetime.now(UTC), onupdate=lambda: datetime.now(UTC))

    def to_dict(self): return {c.name: getattr(self, c.name) for c in self.__table__.columns}
