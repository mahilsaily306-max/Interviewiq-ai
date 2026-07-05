from app.core.database import db
from app.modules.interview.models import Interview
from app.modules.report.models import Analytics, Report


class ReportRepository:
    model = Report

    @classmethod
    def get_by_id(cls, rid: int) -> Report | None: return db.session.get(cls.model, rid)

    @classmethod
    def get_by_id_for_user(cls, rid: int, uid: int) -> Report | None:
        return cls.model.query.filter_by(id=rid, user_id=uid, deleted_at=None).first()

    @classmethod
    def get_user_reports(cls, uid: int):
        return cls.model.query.filter_by(user_id=uid, deleted_at=None).order_by(Report.created_at.desc()).all()

    @classmethod
    def get_by_interview(cls, iid: int, uid: int) -> Report | None:
        return cls.model.query.filter_by(interview_id=iid, user_id=uid).first()

    @classmethod
    def create(cls, **kwargs) -> Report:
        r = Report(**kwargs)
        db.session.add(r)
        db.session.flush()
        return r


class AnalyticsRepository:
    model = Analytics

    @classmethod
    def get_for_user(cls, uid: int) -> Analytics | None:
        return cls.model.query.filter_by(user_id=uid).first()

    @classmethod
    def upsert(cls, uid: int) -> Analytics:
        a = cls.get_for_user(uid)
        if not a:
            a = Analytics(user_id=uid)
            db.session.add(a)
            db.session.flush()
        interviews = Interview.query.filter_by(user_id=uid, deleted_at=None).all()
        completed = [i for i in interviews if i.status == "completed"]
        a.total_interviews = len(interviews)
        a.completed_interviews = len(completed)
        a.total_practice_time = sum((i.duration_minutes or 0) for i in interviews)
        scores = [i.overall_score for i in completed if i.overall_score is not None]
        a.average_score = sum(scores) / len(scores) if scores else 0
        return a
