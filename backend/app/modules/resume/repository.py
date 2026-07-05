from app.core.database import db
from app.modules.resume.models import Resume


class ResumeRepository:
    model = Resume

    @classmethod
    def get_by_id(cls, rid: int) -> Resume | None: return db.session.get(cls.model, rid)

    @classmethod
    def get_by_id_for_user(cls, rid: int, uid: int) -> Resume | None:
        return cls.model.query.filter_by(id=rid, user_id=uid, deleted_at=None).first()

    @classmethod
    def get_user_resumes(cls, uid: int):
        return cls.model.query.filter_by(user_id=uid, deleted_at=None).order_by(Resume.created_at.desc()).all()

    @classmethod
    def create(cls, **kwargs) -> Resume:
        r = cls.model(**kwargs)
        db.session.add(r)
        db.session.flush()
        return r
