from flask import Flask, render_template


def register_error_handlers(app: Flask) -> None:
    @app.errorhandler(403)
    def forbidden(e: Exception) -> tuple[str, int]:
        return render_template("errors/403.html"), 403

    @app.errorhandler(404)
    def not_found(e: Exception) -> tuple[str, int]:
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def internal_error(e: Exception) -> tuple[str, int]:
        app.logger.error("Internal error: %s", e)
        return render_template("errors/500.html"), 500
