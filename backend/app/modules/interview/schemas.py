from dataclasses import dataclass


@dataclass
class QuestionResponse:
    id: int; uuid: str; question_text: str; question_type: str; category: str; difficulty: str; order: int
    answer: dict | None = None

    @classmethod
    def from_model(cls, q):
        return cls(id=q.id, uuid=q.uuid, question_text=q.question_text, question_type=q.question_type,
                   category=q.category or "", difficulty=q.difficulty or "medium", order=q.order,
                   answer=q.answer.to_dict() if q.answer else None)

    def to_dict(self): return self.__dict__


@dataclass
class InterviewResponse:
    id: int; uuid: str; title: str; interview_type: str; role: str | None; company: str | None
    difficulty: str; status: str; total_questions: int; answered_questions: int
    overall_score: float | None; created_at: str | None
    questions: list | None = None

    @classmethod
    def from_model(cls, i, include_questions=False):
        return cls(id=i.id, uuid=i.uuid, title=i.title, interview_type=i.interview_type, role=i.role,
                   company=i.company, difficulty=i.difficulty, status=i.status,
                   total_questions=i.total_questions, answered_questions=i.answered_questions,
                   overall_score=i.overall_score,
                   created_at=i.created_at.isoformat() if i.created_at else None,
                   questions=[QuestionResponse.from_model(q).to_dict() for q in i.questions] if include_questions else None)

    def to_dict(self): return {k: v for k, v in self.__dict__.items() if v is not None}


@dataclass
class AnswerSubmit:
    question_id: int; answer_text: str; time_taken: int = 0
