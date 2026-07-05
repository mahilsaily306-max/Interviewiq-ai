import logging

from app.ai.prompt_manager import PromptManager
from app.core.database import db
from app.modules.learning.repository import LearningPathRepository, ResourceRepository

logger = logging.getLogger(__name__)


class LearningService:
    def __init__(self) -> None:
        self.repo = LearningPathRepository()

    def generate_from_report(self, user_id: int, report_id: int, report_data: dict) -> dict:
        try:
            pm = PromptManager()
            roadmap = pm.generate_learning_roadmap(
                strengths=report_data.get("strengths", []),
                weaknesses=report_data.get("weaknesses", []),
                role=report_data.get("role", "Software Engineer"),
                days=30,
            )
            lp = self.repo.create(
                user_id=user_id, title=roadmap.get("title", "Learning Path"),
                topics=roadmap.get("topics", []),
                report_id=report_id, duration_days=roadmap.get("duration_days", 30),
                difficulty=roadmap.get("difficulty", "intermediate"),
            )
            resources = roadmap.get("resources", [])
            if resources:
                ResourceRepository.bulk_create(lp.id, resources)
            db.session.commit()
            return lp.to_dict()
        except Exception as e:
            logger.exception("Learning path generation failed: %s", e)
            db.session.rollback()
            msg = f"Failed to generate learning path: {e}"
            raise ValueError(msg)

    def get_user_paths(self, user_id: int) -> list:
        return [p.to_dict() for p in self.repo.get_user_paths(user_id)]

    def get_active(self, user_id: int) -> dict | None:
        lp = self.repo.get_active_path(user_id)
        if not lp:
            return None
        result = lp.to_dict()
        result["resources"] = [r.to_dict() for r in ResourceRepository.get_by_path(lp.id)]
        return result
