import logging

from app.ai.prompt_manager import PromptManager

logger = logging.getLogger(__name__)


class AnswerEvaluator:
    def __init__(self) -> None:
        self.prompts = PromptManager()

    def evaluate(self, question: str, answer: str, category: str, difficulty: str) -> dict:
        try:
            return self.prompts.evaluate_answer(question, answer, category, difficulty)
        except Exception as e:
            logger.exception("Answer evaluation failed: %s", e)
            return {
                "score": 0,
                "feedback": "Evaluation failed. Please try again.",
                "strengths": [],
                "improvements": ["Unable to evaluate at this time"],
                "suggested_answer": "",
            }
