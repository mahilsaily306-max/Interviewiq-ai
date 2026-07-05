import json
from dataclasses import dataclass


@dataclass
class ReportResponse:
    id: int; uuid: str; title: str; summary: str | None; overall_score: float | None
    strengths: list | None; weaknesses: list | None; recommendations: list | None
    learning_roadmap: list | None; report_type: str; created_at: str | None

    @classmethod
    def from_model(cls, r):
        return cls(id=r.id, uuid=r.uuid, title=r.title, summary=r.summary, overall_score=r.overall_score,
                   strengths=json.loads(r.strengths) if r.strengths else None,
                   weaknesses=json.loads(r.weaknesses) if r.weaknesses else None,
                   recommendations=json.loads(r.recommendations) if r.recommendations else None,
                   learning_roadmap=json.loads(r.learning_roadmap) if r.learning_roadmap else None,
                   report_type=r.report_type, created_at=r.created_at.isoformat() if r.created_at else None)

    def to_dict(self): return self.__dict__
