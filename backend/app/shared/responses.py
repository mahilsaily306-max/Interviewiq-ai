from typing import Any

from flask import jsonify


def ok(data: Any = None, message: str = "Success") -> tuple:
    body = {"success": True, "message": message}
    if data is not None:
        body["data"] = data
    return jsonify(body), 200


def created(data: Any = None, message: str = "Created") -> tuple:
    body = {"success": True, "message": message}
    if data is not None:
        body["data"] = data
    return jsonify(body), 201


def no_content() -> tuple:
    return "", 204


def error(message: str = "Error", status: int = 400, errors: dict | None = None) -> tuple:
    body = {"success": False, "message": message}
    if errors:
        body["errors"] = errors
    return jsonify(body), status


def paginated(page_data: dict) -> tuple:
    return jsonify({"success": True, **page_data}), 200
