import json
import os
from datetime import UTC

from app.ai.prompt_manager import PromptManager
from app.core.database import db
from app.helpers import extract_text, save_file
from app.modules.resume.models import Resume
from app.modules.resume.repository import ResumeRepository
from app.validators import validate_file_type


class ResumeService:
    def __init__(self) -> None:
        self.repo = ResumeRepository()

    def upload(self, user_id: int, file, upload_folder: str) -> Resume:
        if not validate_file_type(file.filename, {"pdf", "docx", "txt"}):
            msg = "Only PDF, DOCX, and TXT files are allowed"
            raise ValueError(msg)
        filepath = save_file(file, upload_folder)
        parsed_text = extract_text(filepath)
        resume = self.repo.create(
            user_id=user_id, original_filename=file.filename,
            stored_path=filepath, file_type=file.filename.rsplit(".", 1)[1].lower(),
            file_size=os.path.getsize(filepath), parsed_text=parsed_text,
        )
        try:
            pm = PromptManager()
            analysis = pm.analyze_resume(parsed_text)
            resume.extracted_skills = json.dumps(analysis.get("skills", []))
            resume.ats_score = analysis.get("ats_score", 0)
            resume.analysis_json = json.dumps(analysis)
        except Exception as e:
            import logging
            logging.getLogger(__name__).exception("AI resume analysis failed: %s", e)
        db.session.commit()
        from app.modules.notification.service import NotificationService
        NotificationService().resume_analyzed(user_id, resume.id, resume.ats_score or 0)
        try:
            from app.modules.audit.service import log_action
            log_action(user_id, "resume.upload", resource="resume", resource_id=resume.id)
        except Exception:
            pass
        return resume

    def get_user_resumes(self, user_id: int): return self.repo.get_user_resumes(user_id)

    def get_by_id(self, resume_id: int, user_id: int) -> Resume:
        r = self.repo.get_by_id_for_user(resume_id, user_id)
        if not r:
            msg = "Resume not found"
            raise ValueError(msg)
        return r

    def delete(self, resume_id: int, user_id: int) -> None:
        r = self.get_by_id(resume_id, user_id)
        from datetime import datetime
        r.deleted_at = datetime.now(UTC)
        db.session.commit()
        try:
            from app.modules.audit.service import log_action
            log_action(user_id, "resume.delete", resource="resume", resource_id=resume_id)
        except Exception:
            pass
