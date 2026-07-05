import json
import logging

logger = logging.getLogger(__name__)


def process_resume_upload(resume_id: int) -> None:
    from app.ai.parser import ResumeParser
    from app.core.database import db
    from app.models.resume import Resume

    try:
        resume = Resume.query.get(resume_id)
        if not resume:
            logger.warning("Resume %s not found for processing", resume_id)
            return

        parser = ResumeParser()
        result = parser.parse(resume.stored_path)

        resume.extracted_skills = json.dumps(result.get("skills", []))
        resume.ats_score = result.get("ats_score", 0)
        resume.analysis_json = json.dumps(result)
        db.session.commit()
        logger.info("Resume %s processed successfully", resume_id)
    except Exception as e:
        logger.exception("Resume processing failed for %s: %s", resume_id, e)
