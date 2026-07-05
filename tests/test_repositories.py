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


def test_interview_repository_get_by_id(app):
    from app.modules.interview.models import Interview
    from app.modules.interview.repository import InterviewRepository
    with app.app_context():
        u = _user(app)
        i = Interview(user_id=u.id, title="Test")
        db.session.add(i)
        db.session.commit()
        result = InterviewRepository.get_by_id(i.id)
        assert result is not None
        assert result.title == "Test"


def test_interview_repository_get_by_id_none(app):
    from app.modules.interview.repository import InterviewRepository
    with app.app_context():
        result = InterviewRepository.get_by_id(99999)
        assert result is None


def test_interview_repository_get_by_id_for_user(app):
    from app.modules.interview.models import Interview
    from app.modules.interview.repository import InterviewRepository
    with app.app_context():
        u = _user(app)
        i = Interview(user_id=u.id, title="Test")
        db.session.add(i)
        db.session.commit()
        result = InterviewRepository.get_by_id_for_user(i.id, u.id)
        assert result is not None
        assert result.title == "Test"


def test_interview_repository_get_by_id_for_user_wrong_user(app):
    from app.modules.interview.models import Interview
    from app.modules.interview.repository import InterviewRepository
    with app.app_context():
        u = _user(app)
        other = User(email="other@t.com", username="other", full_name="Other")
        other.set_password("p")
        db.session.add(other)
        db.session.flush()
        i = Interview(user_id=other.id, title="Other's")
        db.session.add(i)
        db.session.commit()
        result = InterviewRepository.get_by_id_for_user(i.id, u.id)
        assert result is None


def test_interview_repository_get_user_interviews(app):
    from app.modules.interview.models import Interview
    from app.modules.interview.repository import InterviewRepository
    with app.app_context():
        u = _user(app)
        for title in ["A", "B", "C"]:
            db.session.add(Interview(user_id=u.id, title=title))
        db.session.commit()
        result = InterviewRepository.get_user_interviews(u.id)
        assert len(result) == 3


def test_interview_repository_get_user_interviews_soft_deleted(app):
    from datetime import UTC, datetime
    from app.modules.interview.models import Interview
    from app.modules.interview.repository import InterviewRepository
    with app.app_context():
        u = _user(app)
        db.session.add(Interview(user_id=u.id, title="Visible"))
        deleted = Interview(user_id=u.id, title="Deleted", deleted_at=datetime.now(UTC))
        db.session.add(deleted)
        db.session.commit()
        result = InterviewRepository.get_user_interviews(u.id)
        assert len(result) == 1


def test_interview_repository_create_interview(app):
    from app.modules.interview.repository import InterviewRepository
    with app.app_context():
        u = _user(app)
        i = InterviewRepository.create_interview(user_id=u.id, title="New", interview_type="behavioral", status="pending")
        assert i.id is not None
        assert i.title == "New"
        assert i.interview_type == "behavioral"


def test_interview_repository_get_question(app):
    from app.modules.interview.models import Interview, InterviewQuestion
    from app.modules.interview.repository import InterviewRepository
    with app.app_context():
        u = _user(app)
        i = Interview(user_id=u.id, title="Test")
        db.session.add(i)
        db.session.flush()
        q = InterviewQuestion(interview_id=i.id, question_text="Q?")
        db.session.add(q)
        db.session.commit()
        result = InterviewRepository.get_question(q.id)
        assert result.question_text == "Q?"


def test_interview_repository_get_question_none(app):
    from app.modules.interview.repository import InterviewRepository
    with app.app_context():
        result = InterviewRepository.get_question(99999)
        assert result is None


def test_interview_repository_get_answer(app):
    from app.modules.interview.models import Interview, InterviewQuestion, InterviewAnswer
    from app.modules.interview.repository import InterviewRepository
    with app.app_context():
        u = _user(app)
        i = Interview(user_id=u.id, title="Test")
        db.session.add(i)
        db.session.flush()
        q = InterviewQuestion(interview_id=i.id, question_text="Q?")
        db.session.add(q)
        db.session.flush()
        a = InterviewAnswer(question_id=q.id, answer_text="A")
        db.session.add(a)
        db.session.commit()
        result = InterviewRepository.get_answer(q.id)
        assert result.answer_text == "A"


def test_interview_repository_get_answer_none(app):
    from app.modules.interview.repository import InterviewRepository
    with app.app_context():
        result = InterviewRepository.get_answer(99999)
        assert result is None


def test_interview_repository_create_answer(app):
    from app.modules.interview.models import Interview, InterviewQuestion
    from app.modules.interview.repository import InterviewRepository
    with app.app_context():
        u = _user(app)
        i = Interview(user_id=u.id, title="Test")
        db.session.add(i)
        db.session.flush()
        q = InterviewQuestion(interview_id=i.id, question_text="Q?")
        db.session.add(q)
        db.session.commit()
        a = InterviewRepository.create_answer(question_id=q.id, answer_text="My answer", time_taken_seconds=30)
        assert a.answer_text == "My answer"
        assert a.time_taken_seconds == 30


def test_interview_repository_count_answers_for_interview(app):
    from app.modules.interview.models import Interview, InterviewQuestion, InterviewAnswer
    from app.modules.interview.repository import InterviewRepository
    with app.app_context():
        u = _user(app)
        i = Interview(user_id=u.id, title="Test")
        db.session.add(i)
        db.session.flush()
        for _ in range(3):
            q = InterviewQuestion(interview_id=i.id, question_text="Q?")
            db.session.add(q)
            db.session.flush()
            db.session.add(InterviewAnswer(question_id=q.id, answer_text="A"))
        db.session.commit()
        count = InterviewRepository.count_answers_for_interview(i.id)
        assert count == 3


def test_resume_repository_get_by_id(app):
    from app.modules.resume.models import Resume
    from app.modules.resume.repository import ResumeRepository
    with app.app_context():
        u = _user(app)
        r = Resume(user_id=u.id, original_filename="f.txt", stored_path="/tmp/f.txt", file_type="txt")
        db.session.add(r)
        db.session.commit()
        result = ResumeRepository.get_by_id(r.id)
        assert result.original_filename == "f.txt"


def test_resume_repository_get_by_id_for_user(app):
    from app.modules.resume.models import Resume
    from app.modules.resume.repository import ResumeRepository
    with app.app_context():
        u = _user(app)
        r = Resume(user_id=u.id, original_filename="f.txt", stored_path="/tmp/f.txt", file_type="txt")
        db.session.add(r)
        db.session.commit()
        result = ResumeRepository.get_by_id_for_user(r.id, u.id)
        assert result is not None


def test_resume_repository_get_by_id_for_user_wrong_user(app):
    from app.modules.resume.models import Resume
    from app.modules.resume.repository import ResumeRepository
    with app.app_context():
        u = _user(app)
        other = User(email="o@t.com", username="o", full_name="O")
        other.set_password("p")
        db.session.add(other)
        db.session.flush()
        r = Resume(user_id=other.id, original_filename="f.txt", stored_path="/tmp/f.txt", file_type="txt")
        db.session.add(r)
        db.session.commit()
        result = ResumeRepository.get_by_id_for_user(r.id, u.id)
        assert result is None


def test_resume_repository_get_user_resumes(app):
    from app.modules.resume.models import Resume
    from app.modules.resume.repository import ResumeRepository
    with app.app_context():
        u = _user(app)
        db.session.add(Resume(user_id=u.id, original_filename="a.txt", stored_path="/tmp/a.txt", file_type="txt"))
        db.session.add(Resume(user_id=u.id, original_filename="b.txt", stored_path="/tmp/b.txt", file_type="txt"))
        db.session.commit()
        result = ResumeRepository.get_user_resumes(u.id)
        assert len(result) == 2


def test_resume_repository_get_user_resumes_soft_deleted(app):
    from datetime import UTC, datetime
    from app.modules.resume.models import Resume
    from app.modules.resume.repository import ResumeRepository
    with app.app_context():
        u = _user(app)
        db.session.add(Resume(user_id=u.id, original_filename="a.txt", stored_path="/tmp/a.txt", file_type="txt"))
        db.session.add(Resume(user_id=u.id, original_filename="b.txt", stored_path="/tmp/b.txt", file_type="txt", deleted_at=datetime.now(UTC)))
        db.session.commit()
        result = ResumeRepository.get_user_resumes(u.id)
        assert len(result) == 1


def test_resume_repository_create(app):
    from app.modules.resume.repository import ResumeRepository
    with app.app_context():
        u = _user(app)
        r = ResumeRepository.create(user_id=u.id, original_filename="n.txt", stored_path="/tmp/n.txt", file_type="txt")
        assert r.id is not None


def test_report_repository_get_by_id(app):
    from app.modules.report.models import Report
    from app.modules.report.repository import ReportRepository
    with app.app_context():
        u = _user(app)
        r = Report(user_id=u.id, title="R", report_type="interview")
        db.session.add(r)
        db.session.commit()
        result = ReportRepository.get_by_id(r.id)
        assert result.title == "R"


def test_report_repository_get_by_id_for_user(app):
    from app.modules.report.models import Report
    from app.modules.report.repository import ReportRepository
    with app.app_context():
        u = _user(app)
        r = Report(user_id=u.id, title="R", report_type="interview")
        db.session.add(r)
        db.session.commit()
        result = ReportRepository.get_by_id_for_user(r.id, u.id)
        assert result is not None


def test_report_repository_get_by_id_for_user_wrong_user(app):
    from app.modules.report.models import Report
    from app.modules.report.repository import ReportRepository
    with app.app_context():
        u = _user(app)
        other = User(email="o2@t.com", username="o2", full_name="O2")
        other.set_password("p")
        db.session.add(other)
        db.session.flush()
        r = Report(user_id=other.id, title="R", report_type="interview")
        db.session.add(r)
        db.session.commit()
        result = ReportRepository.get_by_id_for_user(r.id, u.id)
        assert result is None


def test_report_repository_get_user_reports(app):
    from app.modules.report.models import Report
    from app.modules.report.repository import ReportRepository
    with app.app_context():
        u = _user(app)
        db.session.add(Report(user_id=u.id, title="R1", report_type="interview"))
        db.session.add(Report(user_id=u.id, title="R2", report_type="interview"))
        db.session.commit()
        result = ReportRepository.get_user_reports(u.id)
        assert len(result) == 2


def test_report_repository_get_by_interview(app):
    from app.modules.report.models import Report
    from app.modules.report.repository import ReportRepository
    with app.app_context():
        u = _user(app)
        r = Report(user_id=u.id, interview_id=42, title="R", report_type="interview")
        db.session.add(r)
        db.session.commit()
        result = ReportRepository.get_by_interview(42, u.id)
        assert result is not None


def test_report_repository_get_by_interview_not_found(app):
    from app.modules.report.repository import ReportRepository
    with app.app_context():
        result = ReportRepository.get_by_interview(999, 1)
        assert result is None


def test_report_repository_create_report(app):
    from app.modules.report.repository import ReportRepository
    with app.app_context():
        u = _user(app)
        r = ReportRepository.create(user_id=u.id, title="Created", report_type="interview")
        assert r.id is not None


def test_analytics_repository_get_for_user(app):
    from app.modules.report.models import Analytics
    from app.modules.report.repository import AnalyticsRepository
    with app.app_context():
        u = _user(app)
        a = Analytics(user_id=u.id)
        db.session.add(a)
        db.session.commit()
        result = AnalyticsRepository.get_for_user(u.id)
        assert result is not None


def test_analytics_repository_upsert_creates(app):
    from app.modules.report.repository import AnalyticsRepository
    with app.app_context():
        u = _user(app)
        a = AnalyticsRepository.upsert(u.id)
        assert a.user_id == u.id
        assert a.total_interviews == 0


def test_analytics_repository_upsert_updates(app):
    from app.modules.interview.models import Interview
    from app.modules.report.models import Analytics
    from app.modules.report.repository import AnalyticsRepository
    with app.app_context():
        u = _user(app)
        a = Analytics(user_id=u.id, total_interviews=0)
        db.session.add(a)
        db.session.flush()
        db.session.add(Interview(user_id=u.id, title="I1", status="completed", overall_score=80.0))
        db.session.add(Interview(user_id=u.id, title="I2", status="in_progress"))
        db.session.commit()
        result = AnalyticsRepository.upsert(u.id)
        assert result.total_interviews == 2
        assert result.completed_interviews == 1
        assert result.average_score == 80.0


def test_notification_repository_get_user_notifications(app):
    from app.modules.notification.models import Notification
    from app.modules.notification.repository import NotificationRepository
    with app.app_context():
        u = _user(app)
        db.session.add(Notification(user_id=u.id, type="t", title="N1", uuid="u1"))
        db.session.add(Notification(user_id=u.id, type="t", title="N2", uuid="u2"))
        db.session.commit()
        result = NotificationRepository.get_user_notifications(u.id)
        assert len(result) == 2


def test_notification_repository_get_unread_count(app):
    from app.modules.notification.models import Notification
    from app.modules.notification.repository import NotificationRepository
    with app.app_context():
        u = _user(app)
        db.session.add(Notification(user_id=u.id, type="t", title="Unread", uuid="u3", is_read=False))
        db.session.commit()
        count = NotificationRepository.get_unread_count(u.id)
        assert count == 1


def test_notification_repository_create(app):
    from app.modules.notification.repository import NotificationRepository
    with app.app_context():
        u = _user(app)
        n = NotificationRepository.create(user_id=u.id, type="test", title="New")
        assert n.id is not None
        assert n.uuid is not None


def test_notification_repository_mark_read(app):
    from app.modules.notification.models import Notification
    from app.modules.notification.repository import NotificationRepository
    with app.app_context():
        u = _user(app)
        n = Notification(user_id=u.id, type="t", title="Mark", uuid="u4", is_read=False)
        db.session.add(n)
        db.session.commit()
        result = NotificationRepository.mark_read(n.id, u.id)
        assert result.is_read is True


def test_notification_repository_mark_read_wrong_user(app):
    from app.modules.notification.models import Notification
    from app.modules.notification.repository import NotificationRepository
    with app.app_context():
        u = _user(app)
        other = User(email="o3@t.com", username="o3", full_name="O3")
        other.set_password("p")
        db.session.add(other)
        db.session.flush()
        n = Notification(user_id=other.id, type="t", title="Not Yours", uuid="u5")
        db.session.add(n)
        db.session.commit()
        result = NotificationRepository.mark_read(n.id, u.id)
        assert result is None


def test_notification_repository_mark_all_read(app):
    from app.modules.notification.models import Notification
    from app.modules.notification.repository import NotificationRepository
    with app.app_context():
        u = _user(app)
        db.session.add(Notification(user_id=u.id, type="t", title="A", uuid="u6", is_read=False))
        db.session.add(Notification(user_id=u.id, type="t", title="B", uuid="u7", is_read=False))
        db.session.commit()
        NotificationRepository.mark_all_read(u.id)
        count = NotificationRepository.get_unread_count(u.id)
        assert count == 0


def test_learning_path_repository_get_by_id(app):
    from app.modules.learning.models import LearningPath
    from app.modules.learning.repository import LearningPathRepository
    with app.app_context():
        u = _user(app)
        lp = LearningPath(user_id=u.id, title="Path")
        db.session.add(lp)
        db.session.commit()
        result = LearningPathRepository.get_by_id(lp.id)
        assert result.title == "Path"


def test_learning_path_repository_get_user_paths(app):
    from app.modules.learning.models import LearningPath
    from app.modules.learning.repository import LearningPathRepository
    with app.app_context():
        u = _user(app)
        db.session.add(LearningPath(user_id=u.id, title="P1"))
        db.session.add(LearningPath(user_id=u.id, title="P2"))
        db.session.commit()
        result = LearningPathRepository.get_user_paths(u.id)
        assert len(result) == 2


def test_learning_path_repository_get_active_path(app):
    from app.modules.learning.models import LearningPath
    from app.modules.learning.repository import LearningPathRepository
    with app.app_context():
        u = _user(app)
        db.session.add(LearningPath(user_id=u.id, title="Active", status="active"))
        db.session.add(LearningPath(user_id=u.id, title="Completed", status="completed"))
        db.session.commit()
        result = LearningPathRepository.get_active_path(u.id)
        assert result.title == "Active"


def test_learning_path_repository_get_active_path_none(app):
    from app.modules.learning.repository import LearningPathRepository
    with app.app_context():
        u = _user(app)
        result = LearningPathRepository.get_active_path(u.id)
        assert result is None


def test_learning_path_repository_create(app):
    from app.modules.learning.repository import LearningPathRepository
    with app.app_context():
        u = _user(app)
        lp = LearningPathRepository.create(user_id=u.id, title="New Path", topics=["Python", "JS"])
        assert lp.id is not None


def test_learning_path_repository_update_progress(app):
    from app.modules.learning.models import LearningPath
    from app.modules.learning.repository import LearningPathRepository
    with app.app_context():
        u = _user(app)
        lp = LearningPath(user_id=u.id, title="Path")
        db.session.add(lp)
        db.session.commit()
        result = LearningPathRepository.update_progress(lp.id, 50.0)
        assert result.progress == 50.0


def test_learning_path_repository_update_progress_completes(app):
    from app.modules.learning.models import LearningPath
    from app.modules.learning.repository import LearningPathRepository
    with app.app_context():
        u = _user(app)
        lp = LearningPath(user_id=u.id, title="Path")
        db.session.add(lp)
        db.session.commit()
        result = LearningPathRepository.update_progress(lp.id, 100.0)
        assert result.status == "completed"


def test_resource_repository_get_by_path(app):
    from app.modules.learning.models import LearningPath, Resource
    from app.modules.learning.repository import ResourceRepository
    with app.app_context():
        u = _user(app)
        lp = LearningPath(user_id=u.id, title="Path")
        db.session.add(lp)
        db.session.flush()
        db.session.add(Resource(path_id=lp.id, title="R1", order=1))
        db.session.add(Resource(path_id=lp.id, title="R2", order=2))
        db.session.commit()
        result = ResourceRepository.get_by_path(lp.id)
        assert len(result) == 2


def test_resource_repository_bulk_create(app):
    from app.modules.learning.models import LearningPath
    from app.modules.learning.repository import ResourceRepository
    with app.app_context():
        u = _user(app)
        lp = LearningPath(user_id=u.id, title="Path")
        db.session.add(lp)
        db.session.flush()
        resources = [
            {"title": "R1", "url": "http://a.com", "resource_type": "article", "order": 1},
            {"title": "R2", "url": "http://b.com", "resource_type": "video", "order": 2},
        ]
        result = ResourceRepository.bulk_create(lp.id, resources)
        assert len(result) == 2
