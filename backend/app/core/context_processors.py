from flask import current_app


def inject_globals():
    return {
        "app_name": "InterviewIQ AI",
        "app_version": "1.0.0",
        "ai_provider": current_app.config.get("AI_PROVIDER", "openai"),
    }
