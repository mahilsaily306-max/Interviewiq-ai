from datetime import UTC

from app.core.database import db
from app.modules.notification.models import Notification


class NotificationRepository:
    model = Notification

    @classmethod
    def get_user_notifications(cls, uid: int, limit: int = 20):
        return cls.model.query.filter_by(user_id=uid).order_by(Notification.created_at.desc()).limit(limit).all()

    @classmethod
    def get_unread_count(cls, uid: int) -> int:
        return cls.model.query.filter_by(user_id=uid, is_read=False).count()

    @classmethod
    def create(cls, user_id: int, type: str, title: str, **kwargs) -> Notification:
        import uuid
        n = Notification(user_id=user_id, type=type, title=title, uuid=str(uuid.uuid4()), **kwargs)
        db.session.add(n)
        db.session.flush()
        return n

    @classmethod
    def mark_read(cls, nid: int, uid: int) -> Notification | None:
        n = cls.model.query.filter_by(id=nid, user_id=uid).first()
        if n:
            from datetime import datetime
            n.is_read = True
            n.read_at = datetime.now(UTC)
            db.session.flush()
        return n

    @classmethod
    def mark_all_read(cls, uid: int) -> None:
        from datetime import datetime
        cls.model.query.filter_by(user_id=uid, is_read=False).update(
            {"is_read": True, "read_at": datetime.now(UTC)},
        )
        db.session.flush()
