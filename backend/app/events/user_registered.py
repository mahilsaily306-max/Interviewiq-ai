from app.events import on


@on("user.registered")
def handle_user_registered(user_id: int, email: str, **kwargs) -> None:
    from flask import current_app
    current_app.logger.info("User registered: %s (%s)", user_id, email)
