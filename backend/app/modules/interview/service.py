import json

from app.ai.evaluator import AnswerEvaluator
from app.ai.prompt_manager import PromptManager
from app.core.database import db
from app.modules.interview.models import Interview, InterviewAnswer, InterviewQuestion
from app.modules.interview.repository import InterviewRepository
from app.modules.resume.models import Resume


class InterviewService:
    def __init__(self) -> None:
        self.repo = InterviewRepository()

    def create(self, user_id: int, title: str, interview_type: str = "technical",
               role: str = "", company: str = "", difficulty: str = "medium", resume_id: int | None = None) -> Interview:
        resume_text = ""
        if resume_id:
            resume = Resume.query.filter_by(id=resume_id, user_id=user_id).first()
            if resume: resume_text = resume.parsed_text or ""

        interview = self.repo.create_interview(
            user_id=user_id, resume_id=resume_id, title=title, interview_type=interview_type,
            role=role, company=company, difficulty=difficulty, status="pending",
            duration_minutes=60,
        )
        try:
            pm = PromptManager()
            result = pm.generate_interview_questions(resume_text, role, interview_type, difficulty, company)
            for i, qd in enumerate(result.get("questions", [])):
                db.session.add(InterviewQuestion(
                    interview_id=interview.id, question_text=qd["question"],
                    question_type=qd.get("type", interview_type), category=qd.get("category", "general"),
                    difficulty=qd.get("difficulty", difficulty), order=i + 1,
                ))
            interview.total_questions = len(result.get("questions", []))
            interview.status = "in_progress"
        except Exception as e:
            import logging
            logging.getLogger(__name__).exception("Question generation failed: %s", e)
        db.session.commit()
        try:
            from app.modules.audit.service import log_action
            log_action(user_id, "interview.create", resource="interview", resource_id=interview.id)
        except Exception:
            pass
        return interview

    def submit_answer(self, question_id: int, user_id: int, answer_text: str, time_taken: int = 0) -> InterviewAnswer:
        question = self.repo.get_question(question_id)
        if not question:
            msg = "Question not found"
            raise ValueError(msg)
        interview = self.repo.get_by_id(question.interview_id)
        if not interview or interview.user_id != user_id:
            msg = "Interview not found"
            raise ValueError(msg)

        existing = self.repo.get_answer(question_id)
        if existing:
            existing.answer_text = answer_text
            existing.time_taken_seconds = time_taken
            answer = existing
        else:
            answer = self.repo.create_answer(question_id=question_id, answer_text=answer_text, time_taken_seconds=time_taken)

        try:
            evaluator = AnswerEvaluator()
            evaluation = evaluator.evaluate(question.question_text, answer_text, question.category, question.difficulty)
            answer.score = evaluation.get("score")
            answer.feedback = evaluation.get("feedback")
            answer.strengths = json.dumps(evaluation.get("strengths", []))
            answer.improvements = json.dumps(evaluation.get("improvements", []))
            answer.suggested_answer = evaluation.get("suggested_answer")
        except Exception as e:
            import logging
            logging.getLogger(__name__).exception("Evaluation failed: %s", e)

        interview.answered_questions = self.repo.count_answers_for_interview(interview.id)
        if interview.answered_questions >= interview.total_questions:
            interview.status = "completed"
            scores = [a.score for q in interview.questions if q.answer and q.answer.score is not None for a in [q.answer]]
            if scores: interview.overall_score = sum(scores) / len(scores)
            db.session.flush()
            from app.modules.notification.service import NotificationService
            NotificationService().interview_completed(user_id, interview.id, interview.overall_score or 0)
        db.session.commit()
        try:
            from app.modules.audit.service import log_action
            action = "interview.complete" if interview.status == "completed" else "interview.answer"
            log_action(user_id, action, resource="interview", resource_id=interview.id)
        except Exception:
            pass
        return answer

    def get_user_interviews(self, user_id: int): return self.repo.get_user_interviews(user_id)

    def get_by_id(self, interview_id: int, user_id: int) -> Interview:
        i = self.repo.get_by_id_for_user(interview_id, user_id)
        if not i:
            msg = "Interview not found"
            raise ValueError(msg)
        return i
