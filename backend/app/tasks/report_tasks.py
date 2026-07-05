import json
import logging

from app.ai.parser import InterviewParser
from app.ai.prompt_manager import PromptManager

logger = logging.getLogger(__name__)


def generate_report_task(interview_id: int) -> None:
    from app.core.database import db
    from app.models.interview import Interview
    from app.models.report import Report

    try:
        interview = Interview.query.get(interview_id)
        if not interview:
            logger.warning("Interview %s not found", interview_id)
            return

        qa_pairs = InterviewParser.extract_qa_pairs(list(interview.questions))
        prompts = PromptManager()
        result = prompts.generate_report(interview.to_dict(), qa_pairs)

        report = Report(
            user_id=interview.user_id,
            interview_id=interview_id,
            title=f"Report: {interview.title}",
            report_type="interview",
            summary=result.get("summary"),
            overall_score=result.get("overall_score", interview.overall_score),
            strengths=json.dumps(result.get("strengths", [])),
            weaknesses=json.dumps(result.get("weaknesses", [])),
            recommendations=json.dumps(result.get("recommendations", [])),
            learning_roadmap=json.dumps(result.get("learning_roadmap", [])),
        )
        db.session.add(report)
        db.session.commit()
        logger.info("Report generated for interview %s", interview_id)
    except Exception as e:
        logger.exception("Report generation failed for %s: %s", interview_id, e)
