"""Transactional email service for welcome emails and weekly digests."""
from datetime import datetime, timedelta, timezone

from flask import current_app, render_template

from app.clients.email_client import send_email
from app.core.database import db
from app.modules.auth.models import User
from app.modules.report.models import Analytics


def send_welcome_email(user: User) -> bool:
    """Send welcome email after registration."""
    subject = "Welcome to InterviewIQ AI!"
    html = render_template("emails/welcome.html", user=user)
    return send_email(user.email, subject, html)


def send_weekly_digest() -> int:
    """Send weekly progress digest to all active users. Returns count sent."""
    users = User.query.filter_by(is_active=True, deleted_at=None).all()
    sent = 0
    cutoff = datetime.now(timezone.utc) - timedelta(days=7)
    for user in users:
        analytics = Analytics.query.filter_by(user_id=user.id).first()
        if analytics and analytics.total_interviews > 0:
            html = render_template("emails/weekly_digest.html", user=user, analytics=analytics, week=cutoff.strftime("%B %d"))
            if send_email(user.email, f"Your InterviewIQ Weekly Digest — {cutoff.strftime('%B %d')}", html):
                sent += 1
    return sent
