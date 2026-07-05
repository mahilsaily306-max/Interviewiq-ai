import logging

from app.modules.notification.repository import NotificationRepository

logger = logging.getLogger(__name__)


class NotificationService:
    def __init__(self) -> None:
        self.repo = NotificationRepository()

    def notify(self, user_id: int, type: str, title: str, **kwargs):
        return self.repo.create(user_id=user_id, type=type, title=title, **kwargs)

    def interview_completed(self, user_id: int, interview_id: int, score: float) -> None:
        self.repo.create(
            user_id=user_id, type="interview_completed",
            title=f"Interview completed — Score: {score:.0f}/100",
            link=f"/reports/{interview_id}",
        )

    def report_generated(self, user_id: int, report_id: int) -> None:
        self.repo.create(
            user_id=user_id, type="report_generated",
            title="Your interview report is ready",
            message="View your strengths, weaknesses, and personalized learning roadmap.",
            link=f"/reports/{report_id}",
        )

    def resume_analyzed(self, user_id: int, resume_id: int, ats_score: int) -> None:
        self.repo.create(
            user_id=user_id, type="resume_analyzed",
            title=f"Resume analyzed — ATS Score: {ats_score}/100",
            link=f"/resume/{resume_id}",
        )

    def get_notifications(self, user_id: int) -> list:
        return [n.to_dict() for n in self.repo.get_user_notifications(user_id)]

    def get_unread_count(self, user_id: int) -> int:
        return self.repo.get_unread_count(user_id)

    def mark_read(self, notification_id: int, user_id: int):
        return self.repo.mark_read(notification_id, user_id)

    def mark_all_read(self, user_id: int) -> None:
        self.repo.mark_all_read(user_id)
