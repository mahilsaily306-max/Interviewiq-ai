import json

from app.ai.prompts import (
    ANSWER_EVALUATION_SYSTEM,
    INTERVIEW_GENERATION_SYSTEM,
    LEARNING_ROADMAP_SYSTEM,
    REPORT_GENERATION_SYSTEM,
    RESUME_ANALYSIS_SYSTEM,
)
from app.ai.providers import AIProviderFactory


class PromptManager:
    def __init__(self) -> None:
        self.provider = AIProviderFactory.get_provider()

    def generate_interview_questions(
        self, resume_text: str, role: str, interview_type: str, difficulty: str, company: str = "",
    ) -> dict:
        count = 8 if interview_type == "technical" else 6
        user_prompt = f"""Generate {count} interview questions.

Target Role: {role}
Interview Type: {interview_type}
Difficulty: {difficulty}
Company: {company or 'General'}

Resume Context:
{resume_text[:3000] if resume_text else 'No resume provided'}

Return a JSON object with format:
{{"questions": [{{"question": "...", "type": "...", "category": "...", "difficulty": "..."}}]}}"""

        return self.provider.generate_json(INTERVIEW_GENERATION_SYSTEM, user_prompt)

    def evaluate_answer(self, question: str, answer: str, category: str, difficulty: str) -> dict:
        user_prompt = f"""Evaluate this interview answer.

Question: {question}
Category: {category}
Difficulty: {difficulty}

Candidate's Answer:
{answer}

Return JSON with: score (0-100), feedback (string), strengths[], improvements[], suggested_answer."""

        return self.provider.generate_json(ANSWER_EVALUATION_SYSTEM, user_prompt)

    def generate_report(self, interview_data: dict, questions_and_answers: list[dict]) -> dict:
        user_prompt = f"""Generate an interview performance report.

Interview: {json.dumps(interview_data)}
Questions & Answers: {json.dumps(questions_and_answers)}

Return JSON with: summary, overall_score, strengths[], weaknesses[], recommendations[], learning_roadmap[].each roadmap item has: topic, priority, resources."""

        return self.provider.generate_json(REPORT_GENERATION_SYSTEM, user_prompt)

    def analyze_resume(self, resume_text: str) -> dict:
        user_prompt = f"""Analyze this resume and return JSON with:
- "skills" (array of strings)
- "experience_years" (number)
- "education" (array of {{degree, field, institution}})
- "ats_score" (0-100)
- "missing_keywords" (array of strings)
- "improvement_tips" (array of strings)

Resume:
{resume_text[:4000]}"""

        return self.provider.generate_json(RESUME_ANALYSIS_SYSTEM, user_prompt)

    def generate_learning_roadmap(
        self, strengths: list[str], weaknesses: list[str], role: str, days: int = 30,
    ) -> dict:
        user_prompt = f"""Create a {days}-day learning roadmap for a {role} candidate.

Strengths: {json.dumps(strengths)}
Areas to Improve: {json.dumps(weaknesses)}

Return a JSON object with "roadmap" as an array of {{"week": int, "focus": str, "topics": [str], "resources": [str], "goals": [str]}}."""

        return self.provider.generate_json(LEARNING_ROADMAP_SYSTEM, user_prompt)
