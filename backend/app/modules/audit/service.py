from flask import g, request

from app.core.database import db
from app.modules.audit.models import AuditLog


def log_action(user_id: int | None, action: str, resource: str | None = None,
               resource_id: int | None = None, detail: str | None = None) -> None:
    try:
        log = AuditLog(
            user_id=user_id,
            action=action,
            resource=resource,
            resource_id=resource_id,
            detail=detail,
            ip_address=request.remote_addr,
            user_agent=request.headers.get("User-Agent", "")[:500],
        )
        db.session.add(log)
        db.session.flush()
    except Exception:
        db.session.rollback()
