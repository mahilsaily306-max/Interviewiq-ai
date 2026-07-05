from app.events import on


@on("resume.uploaded")
def handle_resume_uploaded(resume_id: int, user_id: int, **kwargs) -> None:
    from app.tasks.resume_tasks import process_resume_upload
    process_resume_upload(resume_id)
