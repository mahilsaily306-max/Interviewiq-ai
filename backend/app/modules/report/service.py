import json

from app.ai.parser import InterviewParser
from app.ai.prompt_manager import PromptManager
from app.core.database import db
from app.modules.interview.models import Interview
from app.modules.report.models import Report
from app.modules.report.repository import AnalyticsRepository, ReportRepository


class ReportService:
    def __init__(self) -> None:
        self.repo = ReportRepository()

    def generate(self, interview_id: int, user_id: int) -> Report:
        interview = Interview.query.filter_by(id=interview_id, user_id=user_id).first()
        if not interview:
            msg = "Interview not found"
            raise ValueError(msg)
        existing = self.repo.get_by_interview(interview_id, user_id)
        if existing: return existing

        qa_pairs = InterviewParser.extract_qa_pairs(list(interview.questions))
        report = self.repo.create(
            user_id=user_id, interview_id=interview_id, title=f"Report: {interview.title}", report_type="interview",
        )
        try:
            pm = PromptManager()
            result = pm.generate_report(interview.to_dict(), qa_pairs)
            report.summary = result.get("summary")
            report.overall_score = result.get("overall_score", interview.overall_score)
            report.strengths = json.dumps(result.get("strengths", []))
            report.weaknesses = json.dumps(result.get("weaknesses", []))
            report.recommendations = json.dumps(result.get("recommendations", []))
            report.learning_roadmap = json.dumps(result.get("learning_roadmap", []))
        except Exception as e:
            import logging
            logging.getLogger(__name__).exception("Report generation failed: %s", e)
        db.session.commit()
        AnalyticsRepository.upsert(user_id)
        db.session.commit()
        from app.modules.notification.service import NotificationService
        NotificationService().report_generated(user_id, report.id)
        try:
            from app.modules.audit.service import log_action
            log_action(user_id, "report.generate", resource="report", resource_id=report.id)
        except Exception:
            pass
        return report

    def get_user_reports(self, user_id: int): return self.repo.get_user_reports(user_id)

    def get_by_id(self, report_id: int, user_id: int) -> Report:
        r = self.repo.get_by_id_for_user(report_id, user_id)
        if not r:
            msg = "Report not found"
            raise ValueError(msg)
        return r
