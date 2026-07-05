from app.core.database import db
from app.modules.learning.models import LearningPath, Resource


class LearningPathRepository:
    model = LearningPath

    @classmethod
    def get_by_id(cls, pid: int) -> LearningPath | None:
        return db.session.get(cls.model, pid)

    @classmethod
    def get_user_paths(cls, uid: int):
        return cls.model.query.filter_by(user_id=uid, deleted_at=None).order_by(LearningPath.created_at.desc()).all()

    @classmethod
    def get_active_path(cls, uid: int) -> LearningPath | None:
        return cls.model.query.filter_by(user_id=uid, status="active", deleted_at=None).first()

    @classmethod
    def create(cls, user_id: int, title: str, topics: list, **kwargs) -> LearningPath:
        import json
        lp = LearningPath(user_id=user_id, title=title, topics_json=json.dumps(topics), **kwargs)
        db.session.add(lp)
        db.session.flush()
        return lp

    @classmethod
    def update_progress(cls, pid: int, progress: float) -> LearningPath:
        lp = cls.get_by_id(pid)
        if lp:
            lp.progress = progress
            if progress >= 100:
                lp.status = "completed"
            db.session.flush()
        return lp


class ResourceRepository:
    model = Resource

    @classmethod
    def get_by_path(cls, path_id: int):
        return cls.model.query.filter_by(path_id=path_id).order_by(Resource.order).all()

    @classmethod
    def bulk_create(cls, path_id: int, resources: list[dict]) -> list[Resource]:
        objs = [Resource(path_id=path_id, **r) for r in resources]
        db.session.add_all(objs)
        db.session.flush()
        return objs
