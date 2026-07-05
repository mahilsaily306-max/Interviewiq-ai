import json
import uuid
from datetime import UTC, datetime

from app.core.database import db
from sqlalchemy import Column, DateTime, Float, ForeignKey, Index, Integer, String, Text


class Interview(db.Model):
    __tablename__ = "interviews"
    __table_args__ = (Index("ix_interviews_user_lookup", "user_id", "deleted_at", "created_at"),)

    id = Column(Integer, primary_key=True)
    uuid = Column(String(36), unique=True, nullable=False, default=lambda: str(uuid.uuid4()))
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    resume_id = Column(Integer, ForeignKey("resumes.id"), nullable=True)
    title = Column(String(500), nullable=False)
    interview_type = Column(String(50), nullable=False, default="technical")
    role = Column(String(255), nullable=True)
    company = Column(String(255), nullable=True)
    difficulty = Column(String(20), default="medium")
    status = Column(String(20), default="pending")
    total_questions = Column(Integer, default=0)
    answered_questions = Column(Integer, default=0)
    overall_score = Column(Float, nullable=True)
    feedback_json = Column(Text, nullable=True)
    duration_minutes = Column(Integer, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(UTC))
    updated_at = Column(DateTime, default=lambda: datetime.now(UTC), onupdate=lambda: datetime.now(UTC))
    deleted_at = Column(DateTime, nullable=True)

    questions = db.relationship("InterviewQuestion", backref="interview", lazy="selectin", cascade="all, delete-orphan", order_by="InterviewQuestion.order")

    def to_dict(self):
        return {
            "id": self.id, "uuid": self.uuid, "user_id": self.user_id, "resume_id": self.resume_id,
            "title": self.title, "interview_type": self.interview_type, "role": self.role,
            "company": self.company, "difficulty": self.difficulty, "status": self.status,
            "total_questions": self.total_questions, "answered_questions": self.answered_questions,
            "overall_score": self.overall_score, "duration_minutes": self.duration_minutes,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }


class InterviewQuestion(db.Model):
    __tablename__ = "interview_questions"
    __table_args__ = (Index("ix_questions_interview_order", "interview_id", "order"),)

    id = Column(Integer, primary_key=True)
    uuid = Column(String(36), unique=True, nullable=False, default=lambda: str(uuid.uuid4()))
    interview_id = Column(Integer, ForeignKey("interviews.id"), nullable=False, index=True)
    question_text = Column(Text, nullable=False)
    question_type = Column(String(50), default="general")
    category = Column(String(100), nullable=True)
    difficulty = Column(String(20), default="medium")
    order = Column(Integer, default=0)
    created_at = Column(DateTime, default=lambda: datetime.now(UTC))

    answer = db.relationship("InterviewAnswer", backref="question", uselist=False, lazy="joined", cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id": self.id, "uuid": self.uuid, "interview_id": self.interview_id,
            "question_text": self.question_text, "question_type": self.question_type,
            "category": self.category, "difficulty": self.difficulty, "order": self.order,
            "answer": self.answer.to_dict() if self.answer else None,
        }


class InterviewAnswer(db.Model):
    __tablename__ = "interview_answers"

    id = Column(Integer, primary_key=True)
    uuid = Column(String(36), unique=True, nullable=False, default=lambda: str(uuid.uuid4()))
    question_id = Column(Integer, ForeignKey("interview_questions.id"), nullable=False, unique=True)
    answer_text = Column(Text, nullable=True)
    score = Column(Float, nullable=True)
    feedback = Column(Text, nullable=True)
    strengths = Column(Text, nullable=True)
    improvements = Column(Text, nullable=True)
    suggested_answer = Column(Text, nullable=True)
    time_taken_seconds = Column(Integer, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(UTC))
    updated_at = Column(DateTime, default=lambda: datetime.now(UTC), onupdate=lambda: datetime.now(UTC))

    def to_dict(self):
        return {
            "id": self.id, "question_id": self.question_id, "answer_text": self.answer_text,
            "score": self.score, "feedback": self.feedback,
            "strengths": json.loads(self.strengths) if self.strengths else None,
            "improvements": json.loads(self.improvements) if self.improvements else None,
            "suggested_answer": self.suggested_answer, "time_taken_seconds": self.time_taken_seconds,
        }
