from app.core.database import db
from app.modules.interview.models import Interview, InterviewAnswer, InterviewQuestion
from sqlalchemy.orm import selectinload


class InterviewRepository:
    model = Interview

    @classmethod
    def get_by_id(cls, iid: int) -> Interview | None: return db.session.get(cls.model, iid)

    @classmethod
    def get_by_id_for_user(cls, iid: int, uid: int) -> Interview | None:
        return cls.model.query.options(
            selectinload(cls.model.questions).joinedload(InterviewQuestion.answer),
        ).filter_by(id=iid, user_id=uid, deleted_at=None).first()

    @classmethod
    def get_user_interviews(cls, uid: int):
        return cls.model.query.filter_by(user_id=uid, deleted_at=None).order_by(Interview.created_at.desc()).all()

    @classmethod
    def create_interview(cls, **kwargs) -> Interview:
        i = Interview(**kwargs)
        db.session.add(i)
        db.session.flush()
        return i

    @classmethod
    def get_question(cls, qid: int) -> InterviewQuestion | None: return db.session.get(InterviewQuestion, qid)

    @classmethod
    def get_answer(cls, qid: int) -> InterviewAnswer | None:
        return InterviewAnswer.query.filter_by(question_id=qid).first()

    @classmethod
    def create_answer(cls, **kwargs) -> InterviewAnswer:
        a = InterviewAnswer(**kwargs)
        db.session.add(a)
        db.session.flush()
        return a

    @classmethod
    def count_answers_for_interview(cls, interview_id: int) -> int:
        return InterviewAnswer.query.join(InterviewQuestion).filter(
            InterviewQuestion.interview_id == interview_id,
        ).count()
