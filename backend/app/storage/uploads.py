import os

from flask import current_app

from app.helpers import extract_text
from app.storage.local import LocalStorage


class UploadManager:
    # WARNING: Render uses an ephemeral filesystem — uploaded files stored
    # in the local UPLOAD_FOLDER will be lost on every deploy/restart.
    # For production, replace LocalStorage with S3Storage (see storage/s3.py)
    # and set UPLOAD_FOLDER to a cloud bucket path.
    def __init__(self) -> None:
        self.storage = LocalStorage(base_path=current_app.config.get("UPLOAD_FOLDER", "uploads"))

    def save_resume(self, file) -> tuple[str, str, str]:
        path = self.storage.save(file, folder="resumes")
        abs_path = os.path.join(current_app.config["UPLOAD_FOLDER"], path)
        text = extract_text(abs_path)
        return path, text, file.filename.rsplit(".", 1)[1].lower()

    def delete_file(self, path: str) -> bool:
        return self.storage.delete(path)

    def get_resume_text(self, path: str) -> str:
        abs_path = os.path.join(current_app.config["UPLOAD_FOLDER"], path)
        if os.path.exists(abs_path):
            return extract_text(abs_path)
        return ""
