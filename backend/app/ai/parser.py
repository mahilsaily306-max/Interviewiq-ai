import logging

from app.ai.prompt_manager import PromptManager
from app.helpers import extract_text

logger = logging.getLogger(__name__)


class ResumeParser:
    def __init__(self) -> None:
        self.prompts = PromptManager()

    def parse(self, filepath: str) -> dict:
        text = extract_text(filepath)
        if not text:
            return {"skills": [], "experience_years": 0, "education": [], "ats_score": 0}

        try:
            return self.prompts.analyze_resume(text)
        except Exception as e:
            logger.exception("Resume AI analysis failed: %s", e)
            return {
                "skills": [],
                "experience_years": 0,
                "education": [],
                "ats_score": 0,
                "missing_keywords": [],
                "improvement_tips": [],
            }


class InterviewParser:
    @staticmethod
    def extract_qa_pairs(questions: list) -> list[dict]:
        result = []
        for q in questions:
            result.append({
                "question": q.question_text,
                "category": q.category,
                "difficulty": q.difficulty,
                "answer": q.answer.answer_text if q.answer else None,
                "score": q.answer.score if q.answer else None,
            })
        return result
