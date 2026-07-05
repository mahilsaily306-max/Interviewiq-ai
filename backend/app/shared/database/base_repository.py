from typing import TypeVar

from sqlalchemy.sql import func

from app.core.database import db

T = TypeVar("T")


class BaseRepository[T]:
    model = None

    @classmethod
    def get_by_id(cls, pk: int) -> T | None:
        return db.session.get(cls.model, pk)

    @classmethod
    def get_by_uuid(cls, uuid: str) -> T | None:
        return cls.model.query.filter_by(uuid=uuid).first()

    @classmethod
    def get_all(cls):
        return cls.model.query.filter_by(deleted_at=None).order_by(cls.model.id.desc()).all()

    @classmethod
    def count(cls) -> int:
        return cls.model.query.filter_by(deleted_at=None).count()

    @classmethod
    def exists(cls, **filters) -> bool:
        return cls.model.query.filter_by(**filters).count() > 0

    @classmethod
    def paginate(cls, page: int = 1, per_page: int = 20):
        from app.shared.pagination import Paginator
        return Paginator(cls.model, page, per_page).execute()

    @classmethod
    def create(cls, commit: bool = False, **kwargs) -> T:
        inst = cls.model(**kwargs)
        db.session.add(inst)
        db.session.flush()
        if commit:
            db.session.commit()
        return inst

    @classmethod
    def update(cls, inst: T, commit: bool = False, **kwargs) -> T:
        for k, v in kwargs.items():
            setattr(inst, k, v)
        db.session.flush()
        if commit:
            db.session.commit()
        return inst

    @classmethod
    def soft_delete(cls, inst: T) -> T:
        inst.deleted_at = func.now()
        db.session.flush()
        return inst

    @classmethod
    def hard_delete(cls, inst: T) -> None:
        db.session.delete(inst)
        db.session.flush()
