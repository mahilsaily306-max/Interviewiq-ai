import uuid
from datetime import UTC, datetime

from app.core.database import db
from sqlalchemy import Column, DateTime, ForeignKey, Index, Integer, String, Text


class Resume(db.Model):
    __tablename__ = "resumes"
    __table_args__ = (Index("ix_resumes_user_lookup", "user_id", "deleted_at", "created_at"),)

    id = Column(Integer, primary_key=True)
    uuid = Column(String(36), unique=True, nullable=False, default=lambda: str(uuid.uuid4()))
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    original_filename = Column(String(500), nullable=False)
    stored_path = Column(String(500), nullable=False)
    file_type = Column(String(10), nullable=False)
    file_size = Column(Integer, default=0)
    parsed_text = Column(Text, nullable=True)
    extracted_skills = Column(Text, nullable=True)
    extracted_experience = Column(Text, nullable=True)
    extracted_education = Column(Text, nullable=True)
    ats_score = Column(Integer, nullable=True)
    analysis_json = Column(Text, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(UTC))
    updated_at = Column(DateTime, default=lambda: datetime.now(UTC), onupdate=lambda: datetime.now(UTC))
    deleted_at = Column(DateTime, nullable=True)

    def to_dict(self):
        import json
        return {
            "id": self.id, "uuid": self.uuid, "user_id": self.user_id,
            "original_filename": self.original_filename, "file_type": self.file_type,
            "file_size": self.file_size, "parsed_text": self.parsed_text,
            "extracted_skills": json.loads(self.extracted_skills) if self.extracted_skills else None,
            "extracted_experience": json.loads(self.extracted_experience) if self.extracted_experience else None,
            "extracted_education": json.loads(self.extracted_education) if self.extracted_education else None,
            "ats_score": self.ats_score,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }
