class AppError(Exception):
    status_code = 500

    def __init__(self, message: str = "Internal server error", status_code: int | None = None) -> None:
        super().__init__(message)
        self.message = message
        if status_code:
            self.status_code = status_code

    def to_dict(self):
        return {"error": self.message, "status": self.status_code}


class NotFoundError(AppError):
    def __init__(self, message: str = "Resource not found") -> None:
        super().__init__(message, status_code=404)


class ValidationError(AppError):
    def __init__(self, message: str = "Validation failed") -> None:
        super().__init__(message, status_code=400)


class AuthError(AppError):
    def __init__(self, message: str = "Authentication required") -> None:
        super().__init__(message, status_code=401)


class ForbiddenError(AppError):
    def __init__(self, message: str = "Forbidden") -> None:
        super().__init__(message, status_code=403)


class ConflictError(AppError):
    def __init__(self, message: str = "Resource already exists") -> None:
        super().__init__(message, status_code=409)


class AIError(AppError):
    def __init__(self, message: str = "AI service error") -> None:
        super().__init__(message, status_code=502)


class StorageError(AppError):
    def __init__(self, message: str = "Storage error") -> None:
        super().__init__(message, status_code=500)
