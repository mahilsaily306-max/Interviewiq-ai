from app.core.database import db
from app.modules.auth.models import Role, User


def _user(app):
    u = User.query.filter_by(email="test@test.com").first()
    if not u:
        u = User(email="test@test.com", username="testuser", full_name="Test")
        u.set_password("password123")
        role = Role.query.filter_by(name="user").first()
        if role:
            u.role_id = role.id
        db.session.add(u)
        db.session.flush()
    return u


def test_interview_service_create(app, monkeypatch):
    from app.modules.interview.service import InterviewService
    monkeypatch.setattr(
        "app.ai.prompt_manager.PromptManager.generate_interview_questions",
        lambda self, resume_text, role, interview_type, difficulty, company: {
            "questions": [
                {"question": "What is OOP?", "type": "technical", "category": "programming", "difficulty": "easy"},
            ]
        },
    )
    with app.app_context():
        u = _user(app)
        svc = InterviewService()
        interview = svc.create(user_id=u.id, title="Test", interview_type="technical", role="Engineer", company="Google", difficulty="hard")
        assert interview.title == "Test"
        assert interview.interview_type == "technical"
        assert interview.role == "Engineer"
        assert interview.company == "Google"
        assert interview.difficulty == "hard"
        assert interview.status == "in_progress"
        assert interview.total_questions == 1


def test_interview_service_create_with_resume(app, monkeypatch):
    from app.modules.resume.models import Resume
    from app.modules.interview.service import InterviewService
    monkeypatch.setattr(
        "app.ai.prompt_manager.PromptManager.generate_interview_questions",
        lambda self, resume_text, role, interview_type, difficulty, company: {"questions": []},
    )
    with app.app_context():
        u = _user(app)
        resume = Resume(user_id=u.id, original_filename="test.txt", stored_path="/tmp/test.txt", file_type="txt", parsed_text="some text")
        db.session.add(resume)
        db.session.flush()
        svc = InterviewService()
        interview = svc.create(user_id=u.id, title="Test", resume_id=resume.id)
        assert interview.resume_id == resume.id


def test_interview_service_create_ai_failure(app, monkeypatch):
    from app.modules.interview.service import InterviewService
    monkeypatch.setattr(
        "app.ai.prompt_manager.PromptManager.generate_interview_questions",
        lambda self, resume_text, role, interview_type, difficulty, company: (_ for _ in ()).throw(Exception("AI down")),
    )
    with app.app_context():
        u = _user(app)
        svc = InterviewService()
        interview = svc.create(user_id=u.id, title="Test")
        assert interview.status == "pending"
        assert interview.total_questions == 0


def test_interview_service_submit_answer(app, monkeypatch):
    from app.modules.interview.models import Interview, InterviewQuestion
    from app.modules.interview.service import InterviewService
    monkeypatch.setattr(
        "app.ai.evaluator.AnswerEvaluator.evaluate",
        lambda self, question, answer, category, difficulty: {
            "score": 85, "feedback": "Good", "strengths": ["clear"], "improvements": ["depth"], "suggested_answer": "Better answer",
        },
    )
    with app.app_context():
        u = _user(app)
        interview = Interview(user_id=u.id, title="Test", status="in_progress", total_questions=1)
        db.session.add(interview)
        db.session.flush()
        q = InterviewQuestion(interview_id=interview.id, question_text="What is OOP?", category="tech", difficulty="easy")
        db.session.add(q)
        db.session.commit()
        svc = InterviewService()
        answer = svc.submit_answer(question_id=q.id, user_id=u.id, answer_text="My answer", time_taken=30)
        assert answer.answer_text == "My answer"
        assert answer.score == 85
        assert answer.feedback == "Good"


def test_interview_service_submit_answer_not_found(app):
    from app.modules.interview.service import InterviewService
    with app.app_context():
        svc = InterviewService()
        try:
            svc.submit_answer(question_id=99999, user_id=1, answer_text="test")
            assert False
        except ValueError as e:
            assert "Question not found" in str(e)


def test_interview_service_submit_answer_wrong_user(app, monkeypatch):
    from app.modules.interview.models import Interview, InterviewQuestion
    from app.modules.interview.service import InterviewService
    monkeypatch.setattr(
        "app.ai.evaluator.AnswerEvaluator.evaluate",
        lambda self, question, answer, category, difficulty: {
            "score": 0, "feedback": "", "strengths": [], "improvements": [], "suggested_answer": "",
        },
    )
    with app.app_context():
        u = _user(app)
        other = User(email="other@test.com", username="other", full_name="Other")
        other.set_password("password123")
        db.session.add(other)
        db.session.flush()
        interview = Interview(user_id=other.id, title="Test", status="in_progress", total_questions=1)
        db.session.add(interview)
        db.session.flush()
        q = InterviewQuestion(interview_id=interview.id, question_text="What is OOP?", category="tech", difficulty="easy")
        db.session.add(q)
        db.session.commit()
        svc = InterviewService()
        try:
            svc.submit_answer(question_id=q.id, user_id=u.id, answer_text="test")
            assert False
        except ValueError as e:
            assert "Interview not found" in str(e)


def test_interview_service_submit_answer_updates_existing(app, monkeypatch):
    from app.modules.interview.models import Interview, InterviewQuestion, InterviewAnswer
    from app.modules.interview.service import InterviewService
    monkeypatch.setattr(
        "app.ai.evaluator.AnswerEvaluator.evaluate",
        lambda self, question, answer, category, difficulty: {
            "score": 90, "feedback": "Excellent", "strengths": [], "improvements": [], "suggested_answer": "",
        },
    )
    with app.app_context():
        u = _user(app)
        interview = Interview(user_id=u.id, title="Test", status="in_progress", total_questions=1)
        db.session.add(interview)
        db.session.flush()
        q = InterviewQuestion(interview_id=interview.id, question_text="What is OOP?", category="tech", difficulty="easy")
        db.session.add(q)
        db.session.flush()
        existing = InterviewAnswer(question_id=q.id, answer_text="old answer")
        db.session.add(existing)
        db.session.commit()
        svc = InterviewService()
        answer = svc.submit_answer(question_id=q.id, user_id=u.id, answer_text="updated answer", time_taken=10)
        assert answer.answer_text == "updated answer"
        assert answer.time_taken_seconds == 10


def test_interview_service_submit_answer_completes_interview(app, monkeypatch):
    from app.modules.interview.models import Interview, InterviewQuestion
    from app.modules.interview.service import InterviewService
    monkeypatch.setattr(
        "app.ai.evaluator.AnswerEvaluator.evaluate",
        lambda self, question, answer, category, difficulty: {
            "score": 80, "feedback": "Good", "strengths": [], "improvements": [], "suggested_answer": "",
        },
    )
    with app.app_context():
        u = _user(app)
        interview = Interview(user_id=u.id, title="Test", status="in_progress", total_questions=1)
        db.session.add(interview)
        db.session.flush()
        q = InterviewQuestion(interview_id=interview.id, question_text="What is OOP?", category="tech", difficulty="easy")
        db.session.add(q)
        db.session.commit()
        svc = InterviewService()
        answer = svc.submit_answer(question_id=q.id, user_id=u.id, answer_text="answer")
        assert interview.status == "completed"
        assert answer.score == 80.0


def test_interview_service_get_by_id(app):
    from app.modules.interview.models import Interview
    from app.modules.interview.service import InterviewService
    with app.app_context():
        u = _user(app)
        interview = Interview(user_id=u.id, title="Test")
        db.session.add(interview)
        db.session.commit()
        svc = InterviewService()
        result = svc.get_by_id(interview.id, u.id)
        assert result.title == "Test"


def test_interview_service_get_by_id_not_found(app):
    from app.modules.interview.service import InterviewService
    with app.app_context():
        svc = InterviewService()
        try:
            svc.get_by_id(99999, 1)
            assert False
        except ValueError as e:
            assert "Interview not found" in str(e)


def test_interview_service_get_user_interviews(app):
    from app.modules.interview.models import Interview
    from app.modules.interview.service import InterviewService
    with app.app_context():
        u = _user(app)
        for i in range(3):
            db.session.add(Interview(user_id=u.id, title=f"Test {i}"))
        db.session.commit()
        svc = InterviewService()
        result = svc.get_user_interviews(u.id)
        assert len(result) == 3


def test_report_service_generate(app, monkeypatch):
    from app.modules.interview.models import Interview
    from app.modules.report.service import ReportService
    monkeypatch.setattr(
        "app.ai.prompt_manager.PromptManager.generate_report",
        lambda self, interview_data, questions_and_answers: {
            "summary": "Good performance", "overall_score": 85,
            "strengths": ["communication"], "weaknesses": ["depth"],
            "recommendations": ["practice more"], "learning_roadmap": [],
        },
    )
    monkeypatch.setattr("app.modules.report.repository.AnalyticsRepository.upsert", lambda uid: None)
    with app.app_context():
        u = _user(app)
        interview = Interview(user_id=u.id, title="Test", status="completed", overall_score=85.0)
        db.session.add(interview)
        db.session.commit()
        svc = ReportService()
        report = svc.generate(interview.id, u.id)
        assert report.title == "Report: Test"
        assert report.overall_score == 85


def test_report_service_generate_not_found(app):
    from app.modules.report.service import ReportService
    with app.app_context():
        svc = ReportService()
        try:
            svc.generate(99999, 1)
            assert False
        except ValueError as e:
            assert "Interview not found" in str(e)


def test_report_service_generate_existing(app, monkeypatch):
    from app.modules.interview.models import Interview
    from app.modules.report.models import Report
    from app.modules.report.service import ReportService
    with app.app_context():
        u = _user(app)
        interview = Interview(user_id=u.id, title="Test", status="completed")
        db.session.add(interview)
        db.session.flush()
        existing = Report(user_id=u.id, interview_id=interview.id, title="Existing")
        db.session.add(existing)
        db.session.commit()
        svc = ReportService()
        report = svc.generate(interview.id, u.id)
        assert report.title == "Existing"


def test_report_service_generate_ai_failure(app, monkeypatch):
    from app.modules.interview.models import Interview
    from app.modules.report.service import ReportService
    monkeypatch.setattr(
        "app.ai.prompt_manager.PromptManager.generate_report",
        lambda self, interview_data, questions_and_answers: (_ for _ in ()).throw(Exception("AI down")),
    )
    monkeypatch.setattr("app.modules.report.repository.AnalyticsRepository.upsert", lambda uid: None)
    with app.app_context():
        u = _user(app)
        interview = Interview(user_id=u.id, title="Test", status="completed")
        db.session.add(interview)
        db.session.commit()
        svc = ReportService()
        report = svc.generate(interview.id, u.id)
        assert report.summary is None


def test_report_service_get_by_id(app):
    from app.modules.report.models import Report
    from app.modules.report.service import ReportService
    with app.app_context():
        u = _user(app)
        r = Report(user_id=u.id, title="My Report", report_type="interview")
        db.session.add(r)
        db.session.commit()
        svc = ReportService()
        result = svc.get_by_id(r.id, u.id)
        assert result.title == "My Report"


def test_report_service_get_by_id_not_found(app):
    from app.modules.report.service import ReportService
    with app.app_context():
        svc = ReportService()
        try:
            svc.get_by_id(99999, 1)
            assert False
        except ValueError as e:
            assert "Report not found" in str(e)


def test_report_service_get_user_reports(app):
    from app.modules.report.models import Report
    from app.modules.report.service import ReportService
    with app.app_context():
        u = _user(app)
        for i in range(2):
            db.session.add(Report(user_id=u.id, title=f"R{i}", report_type="interview"))
        db.session.commit()
        svc = ReportService()
        result = svc.get_user_reports(u.id)
        assert len(result) == 2


def test_resume_service_upload(app, monkeypatch, tmp_path):
    from app.modules.resume.service import ResumeService
    import io
    monkeypatch.setattr("app.modules.resume.service.extract_text", lambda p: "parsed text")
    monkeypatch.setattr("app.modules.resume.service.save_file", lambda f, folder: str(tmp_path / "resume.txt"))
    monkeypatch.setattr("app.modules.resume.service.os.path.getsize", lambda p: 100)
    monkeypatch.setattr("app.ai.prompt_manager.PromptManager.analyze_resume", lambda self, text: {
        "skills": ["Python"], "ats_score": 90, "analysis": {"score": 90},
    })
    with app.app_context():
        u = _user(app)
        svc = ResumeService()
        file = io.BytesIO(b"test content")
        file.filename = "resume.txt"
        resume = svc.upload(user_id=u.id, file=file, upload_folder=str(tmp_path))
        assert resume.original_filename == "resume.txt"
        assert resume.file_type == "txt"


def test_resume_service_upload_invalid_type(app):
    from app.modules.resume.service import ResumeService
    import io
    with app.app_context():
        u = _user(app)
        svc = ResumeService()
        file = io.BytesIO(b"bad")
        file.filename = "evil.exe"
        try:
            svc.upload(user_id=u.id, file=file, upload_folder="/tmp")
            assert False
        except ValueError as e:
            assert "Only PDF, DOCX, and TXT files are allowed" in str(e)


def test_resume_service_upload_ai_failure(app, monkeypatch, tmp_path):
    from app.modules.resume.service import ResumeService
    import io
    monkeypatch.setattr("app.modules.resume.service.extract_text", lambda p: "parsed text")
    monkeypatch.setattr("app.modules.resume.service.save_file", lambda f, folder: str(tmp_path / "resume.txt"))
    monkeypatch.setattr("app.modules.resume.service.os.path.getsize", lambda p: 100)
    monkeypatch.setattr(
        "app.ai.prompt_manager.PromptManager.analyze_resume",
        lambda self, text: (_ for _ in ()).throw(Exception("AI down")),
    )
    with app.app_context():
        u = _user(app)
        svc = ResumeService()
        file = io.BytesIO(b"test")
        file.filename = "resume.txt"
        resume = svc.upload(user_id=u.id, file=file, upload_folder=str(tmp_path))
        assert resume.ats_score is None


def test_resume_service_get_by_id(app, monkeypatch):
    from app.modules.resume.models import Resume
    from app.modules.resume.service import ResumeService
    with app.app_context():
        u = _user(app)
        r = Resume(user_id=u.id, original_filename="test.txt", stored_path="/tmp/t.txt", file_type="txt")
        db.session.add(r)
        db.session.commit()
        svc = ResumeService()
        result = svc.get_by_id(r.id, u.id)
        assert result.original_filename == "test.txt"


def test_resume_service_get_by_id_not_found(app):
    from app.modules.resume.service import ResumeService
    with app.app_context():
        svc = ResumeService()
        try:
            svc.get_by_id(99999, 1)
            assert False
        except ValueError as e:
            assert "Resume not found" in str(e)


def test_resume_service_delete(app, monkeypatch):
    from app.modules.resume.models import Resume
    from app.modules.resume.service import ResumeService
    with app.app_context():
        u = _user(app)
        r = Resume(user_id=u.id, original_filename="test.txt", stored_path="/tmp/t.txt", file_type="txt")
        db.session.add(r)
        db.session.commit()
        svc = ResumeService()
        svc.delete(r.id, u.id)
        assert r.deleted_at is not None


def test_resume_service_delete_not_found(app):
    from app.modules.resume.service import ResumeService
    with app.app_context():
        svc = ResumeService()
        try:
            svc.delete(99999, 1)
            assert False
        except ValueError as e:
            assert "Resume not found" in str(e)


def test_resume_service_get_user_resumes(app):
    from app.modules.resume.models import Resume
    from app.modules.resume.service import ResumeService
    with app.app_context():
        u = _user(app)
        for i in range(2):
            db.session.add(Resume(user_id=u.id, original_filename=f"r{i}.txt", stored_path=f"/tmp/{i}.txt", file_type="txt"))
        db.session.commit()
        svc = ResumeService()
        result = svc.get_user_resumes(u.id)
        assert len(result) == 2


def test_notification_service_notify(app):
    from app.modules.notification.service import NotificationService
    with app.app_context():
        u = _user(app)
        svc = NotificationService()
        n = svc.notify(user_id=u.id, type="test", title="Test notification")
        assert n is not None
        assert n.title == "Test notification"


def test_notification_service_interview_completed(app):
    from app.modules.notification.service import NotificationService
    with app.app_context():
        u = _user(app)
        svc = NotificationService()
        svc.interview_completed(u.id, 1, 85.5)
        notifications = svc.get_notifications(u.id)
        assert len(notifications) >= 1
        assert "Score: 86" in notifications[0]["title"]


def test_notification_service_report_generated(app):
    from app.modules.notification.service import NotificationService
    with app.app_context():
        u = _user(app)
        svc = NotificationService()
        svc.report_generated(u.id, 1)
        notifications = svc.get_notifications(u.id)
        assert len(notifications) >= 1
        assert "report is ready" in notifications[0]["title"]


def test_notification_service_resume_analyzed(app):
    from app.modules.notification.service import NotificationService
    with app.app_context():
        u = _user(app)
        svc = NotificationService()
        svc.resume_analyzed(u.id, 1, 75)
        notifications = svc.get_notifications(u.id)
        assert len(notifications) >= 1
        assert "ATS Score: 75" in notifications[0]["title"]


def test_notification_service_get_unread_count(app):
    from app.modules.notification.service import NotificationService
    with app.app_context():
        u = _user(app)
        svc = NotificationService()
        svc.notify(user_id=u.id, type="test", title="Unread")
        count = svc.get_unread_count(u.id)
        assert count >= 1


def test_notification_service_mark_read(app):
    from app.modules.notification.service import NotificationService
    with app.app_context():
        u = _user(app)
        svc = NotificationService()
        n = svc.notify(user_id=u.id, type="test", title="Mark me")
        svc.mark_read(n.id, u.id)
        count = svc.get_unread_count(u.id)
        assert count == 0


def test_notification_service_mark_all_read(app):
    from app.modules.notification.service import NotificationService
    with app.app_context():
        u = _user(app)
        svc = NotificationService()
        svc.notify(user_id=u.id, type="test", title="N1")
        svc.notify(user_id=u.id, type="test", title="N2")
        svc.mark_all_read(u.id)
        count = svc.get_unread_count(u.id)
        assert count == 0


def test_learning_service_generate_from_report(app, monkeypatch):
    from app.modules.report.models import Report
    from app.modules.learning.service import LearningService
    monkeypatch.setattr(
        "app.ai.prompt_manager.PromptManager.generate_learning_roadmap",
        lambda self, strengths, weaknesses, role, days: {
            "title": "Python Path", "topics": ["Python"], "duration_days": 30,
            "difficulty": "intermediate", "resources": [{"title": "Book", "url": "http://example.com", "resource_type": "article", "order": 1}],
        },
    )
    with app.app_context():
        u = _user(app)
        report = Report(user_id=u.id, title="Report", report_type="interview")
        db.session.add(report)
        db.session.commit()
        svc = LearningService()
        result = svc.generate_from_report(u.id, report.id, {"strengths": ["Python"], "weaknesses": ["JS"], "role": "Engineer"})
        assert result["title"] == "Python Path"


def test_learning_service_generate_from_report_failure(app, monkeypatch):
    from app.modules.learning.service import LearningService
    monkeypatch.setattr(
        "app.ai.prompt_manager.PromptManager.generate_learning_roadmap",
        lambda self, strengths, weaknesses, role, days: (_ for _ in ()).throw(Exception("AI down")),
    )
    with app.app_context():
        u = _user(app)
        svc = LearningService()
        try:
            svc.generate_from_report(u.id, 1, {"strengths": [], "weaknesses": [], "role": "Engineer"})
            assert False
        except ValueError as e:
            assert "Failed to generate learning path" in str(e)


def test_learning_service_generate_from_report_no_resources(app, monkeypatch):
    from app.modules.report.models import Report
    from app.modules.learning.service import LearningService
    monkeypatch.setattr(
        "app.ai.prompt_manager.PromptManager.generate_learning_roadmap",
        lambda self, strengths, weaknesses, role, days: {
            "title": "Path", "topics": [], "duration_days": 30, "difficulty": "beginner", "resources": [],
        },
    )
    with app.app_context():
        u = _user(app)
        report = Report(user_id=u.id, title="R", report_type="interview")
        db.session.add(report)
        db.session.commit()
        svc = LearningService()
        result = svc.generate_from_report(u.id, report.id, {"strengths": [], "weaknesses": [], "role": "Engineer"})
        assert result["title"] == "Path"


def test_learning_service_get_user_paths(app):
    from app.modules.learning.models import LearningPath
    from app.modules.learning.service import LearningService
    with app.app_context():
        u = _user(app)
        db.session.add(LearningPath(user_id=u.id, title="Path 1"))
        db.session.add(LearningPath(user_id=u.id, title="Path 2"))
        db.session.commit()
        svc = LearningService()
        result = svc.get_user_paths(u.id)
        assert len(result) == 2


def test_learning_service_get_active(app):
    from app.modules.learning.models import LearningPath, Resource
    from app.modules.learning.service import LearningService
    with app.app_context():
        u = _user(app)
        lp = LearningPath(user_id=u.id, title="Active Path", status="active")
        db.session.add(lp)
        db.session.flush()
        r = Resource(path_id=lp.id, title="Resource 1", order=1)
        db.session.add(r)
        db.session.commit()
        svc = LearningService()
        result = svc.get_active(u.id)
        assert result is not None
        assert result["title"] == "Active Path"
        assert len(result["resources"]) == 1


def test_learning_service_get_active_none(app):
    from app.modules.learning.service import LearningService
    with app.app_context():
        u = _user(app)
        svc = LearningService()
        result = svc.get_active(u.id)
        assert result is None
