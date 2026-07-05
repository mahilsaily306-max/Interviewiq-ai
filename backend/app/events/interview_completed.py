from app.events import on


@on("interview.completed")
def handle_interview_completed(interview_id: int, user_id: int, **kwargs) -> None:
    from app.tasks.report_tasks import generate_report_task
    generate_report_task(interview_id)
