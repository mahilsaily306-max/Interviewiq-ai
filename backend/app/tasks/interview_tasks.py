import logging

logger = logging.getLogger(__name__)


def generate_questions_task(interview_id: int) -> None:
    from app.ai.prompt_manager import PromptManager
    from app.core.database import db
    from app.models.interview import Interview, InterviewQuestion
    from app.models.resume import Resume

    try:
        interview = Interview.query.get(interview_id)
        if not interview:
            logger.warning("Interview %s not found", interview_id)
            return

        resume_text = ""
        if interview.resume_id:
            resume = Resume.query.get(interview.resume_id)
            if resume:
                resume_text = resume.parsed_text or ""

        prompts = PromptManager()
        result = prompts.generate_interview_questions(
            resume_text=resume_text,
            role=interview.role or "",
            interview_type=interview.interview_type,
            difficulty=interview.difficulty,
            company=interview.company or "",
        )

        for i, q_data in enumerate(result.get("questions", [])):
            q = InterviewQuestion(
                interview_id=interview.id,
                question_text=q_data["question"],
                question_type=q_data.get("type", interview.interview_type),
                category=q_data.get("category", "general"),
                difficulty=q_data.get("difficulty", interview.difficulty),
                order=i + 1,
            )
            db.session.add(q)

        interview.total_questions = len(result.get("questions", []))
        interview.status = "in_progress"
        db.session.commit()
        logger.info("Questions generated for interview %s", interview_id)
    except Exception as e:
        logger.exception("Question generation failed for %s: %s", interview_id, e)
