import json
from dataclasses import dataclass


@dataclass
class ResumeResponse:
    id: int
    uuid: str
    original_filename: str
    file_type: str
    file_size: int
    ats_score: int | None
    extracted_skills: list | None
    created_at: str | None

    @classmethod
    def from_model(cls, resume) -> "ResumeResponse":
        return cls(
            id=resume.id, uuid=resume.uuid,
            original_filename=resume.original_filename,
            file_type=resume.file_type, file_size=resume.file_size,
            ats_score=resume.ats_score,
            extracted_skills=json.loads(resume.extracted_skills) if resume.extracted_skills else None,
            created_at=resume.created_at.isoformat() if resume.created_at else None,
        )

    def to_dict(self) -> dict: return self.__dict__
