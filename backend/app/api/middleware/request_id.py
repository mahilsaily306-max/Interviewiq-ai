import uuid

from flask import g


class RequestIDMiddleware:
    def __init__(self, app=None) -> None:
        if app:
            self.init_app(app)

    def init_app(self, app) -> None:
        @app.before_request
        def assign_request_id() -> None:
            g.request_id = str(uuid.uuid4())[:8]
            g.start_time = __import__("time").time()

        @app.after_request
        def add_request_id_header(response):
            if hasattr(g, "request_id"):
                response.headers["X-Request-ID"] = g.request_id
            return response
