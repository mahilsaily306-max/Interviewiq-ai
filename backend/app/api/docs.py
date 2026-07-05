"""OpenAPI documentation setup using APISpec + Flask-Swagger-UI."""
from apispec import APISpec
from apispec.ext.marshmallow import MarshmallowPlugin
from flask import jsonify
from flask_swagger_ui import get_swaggerui_blueprint
from marshmallow import Schema, fields

spec = APISpec(
    title="InterviewIQ AI API",
    version="1.0.0",
    openapi_version="3.0.2",
    info=dict(description="AI-powered interview preparation platform"),
    plugins=[MarshmallowPlugin()],
)

SWAGGER_URL = "/api/docs"
API_SPEC_URL = "/api/swagger.json"

swaggerui_bp = get_swaggerui_blueprint(SWAGGER_URL, API_SPEC_URL, config={"app_name": "InterviewIQ AI"})


# ---------------------------------------------------------------------------
# Marshmallow schemas for documentation
# ---------------------------------------------------------------------------

class ErrorResponse(Schema):
    error = fields.String(metadata={"description": "Error message"})


class LoginRequest(Schema):
    email = fields.Email(required=True, metadata={"description": "User email"})
    password = fields.String(required=True, metadata={"description": "User password"})


class RegisterRequest(Schema):
    email = fields.Email(required=True)
    username = fields.String(required=True)
    password = fields.String(required=True)
    full_name = fields.String(metadata={"description": "Display name"})


class UserResponse(Schema):
    id = fields.Integer()
    uuid = fields.String()
    email = fields.Email()
    username = fields.String()
    full_name = fields.String()
    bio = fields.String()
    avatar_url = fields.String()
    role = fields.String()
    is_admin = fields.Boolean()
    created_at = fields.String()


class TokenResponse(Schema):
    token = fields.String(metadata={"description": "JWT token"})
    user = fields.Nested(UserResponse)


class ResumeResponse(Schema):
    id = fields.Integer()
    uuid = fields.String()
    user_id = fields.Integer()
    original_filename = fields.String()
    file_type = fields.String()
    file_size = fields.Integer()
    parsed_text = fields.String()
    extracted_skills = fields.List(fields.String())
    extracted_experience = fields.Raw()
    extracted_education = fields.Raw()
    ats_score = fields.Integer()
    created_at = fields.String()


class InterviewResponse(Schema):
    id = fields.Integer()
    uuid = fields.String()
    user_id = fields.Integer()
    resume_id = fields.Integer()
    title = fields.String()
    interview_type = fields.String()
    role = fields.String()
    company = fields.String()
    difficulty = fields.String()
    status = fields.String()
    total_questions = fields.Integer()
    answered_questions = fields.Integer()
    overall_score = fields.Float()
    duration_minutes = fields.Integer()
    created_at = fields.String()


class InterviewQuestionResponse(Schema):
    id = fields.Integer()
    uuid = fields.String()
    interview_id = fields.Integer()
    question_text = fields.String()
    question_type = fields.String()
    category = fields.String()
    difficulty = fields.String()
    order = fields.Integer()
    answer = fields.Raw()


class CreateInterviewRequest(Schema):
    title = fields.String(required=True)
    type = fields.String(metadata={"data_key": "type", "description": "technical | behavioral | general"})
    role = fields.String()
    company = fields.String()
    difficulty = fields.String(metadata={"description": "easy | medium | hard"})
    resume_id = fields.Integer()


class SubmitAnswerRequest(Schema):
    question_id = fields.Integer(required=True)
    answer_text = fields.String(required=True)
    time_taken = fields.Integer(metadata={"description": "Time in seconds"})


class HealthResponse(Schema):
    status = fields.String()
    database = fields.String()
    version = fields.String()


class SuccessResponse(Schema):
    success = fields.Boolean()


class ReportResponse(Schema):
    id = fields.Integer()
    report_url = fields.String()

# ---------------------------------------------------------------------------
# Path registration
# ---------------------------------------------------------------------------

BASE_AUTH = "/auth/api"
BASE_RESUME = "/resume/api"
BASE_INTERVIEWS = "/interviews/api"
BASE_CREATE = "/api/interviews"

spec.path(
    path=f"{BASE_AUTH}/login",
    operations={
        "post": {
            "summary": "Authenticate user",
            "description": "Login with email and password to receive a JWT token",
            "requestBody": {
                "content": {"application/json": {"schema": LoginRequest}},
                "required": True,
            },
            "responses": {
                "200": {"description": "Login successful", "content": {"application/json": {"schema": TokenResponse}}},
                "401": {"description": "Invalid credentials", "content": {"application/json": {"schema": ErrorResponse}}},
            },
        },
    },
)

spec.path(
    path=f"{BASE_AUTH}/register",
    operations={
        "post": {
            "summary": "Register a new user",
            "description": "Create a new user account",
            "requestBody": {
                "content": {"application/json": {"schema": RegisterRequest}},
                "required": True,
            },
            "responses": {
                "201": {"description": "User created", "content": {"application/json": {"schema": UserResponse}}},
                "400": {"description": "Validation error", "content": {"application/json": {"schema": ErrorResponse}}},
            },
        },
    },
)

spec.path(
    path=f"{BASE_AUTH}/me",
    operations={
        "get": {
            "summary": "Get current user",
            "description": "Return the authenticated user's profile",
            "security": [{"bearerAuth": []}],
            "responses": {
                "200": {"description": "User profile", "content": {"application/json": {"schema": UserResponse}}},
            },
        },
    },
)

spec.path(
    path="/health",
    operations={
        "get": {
            "summary": "Health check",
            "description": "Check API health status",
            "responses": {
                "200": {"description": "Service healthy", "content": {"application/json": {"schema": HealthResponse}}},
            },
        },
    },
)

spec.path(
    path=f"{BASE_RESUME}/upload",
    operations={
        "post": {
            "summary": "Upload resume",
            "description": "Upload a resume file (PDF, DOCX)",
            "security": [{"bearerAuth": []}],
            "requestBody": {
                "content": {"multipart/form-data": {"schema": {"type": "object", "properties": {"file": {"type": "string", "format": "binary"}}}}},
                "required": True,
            },
            "responses": {
                "201": {"description": "Resume uploaded", "content": {"application/json": {"schema": ResumeResponse}}},
                "400": {"description": "Invalid file", "content": {"application/json": {"schema": ErrorResponse}}},
            },
        },
    },
)

spec.path(
    path=f"{BASE_RESUME}/list",
    operations={
        "get": {
            "summary": "List resumes",
            "description": "List all resumes for the current user",
            "security": [{"bearerAuth": []}],
            "responses": {
                "200": {
                    "description": "List of resumes",
                    "content": {"application/json": {"schema": {"type": "array", "items": {"$ref": "#/components/schemas/ResumeResponse"}}}},
                },
            },
        },
    },
)

spec.path(
    path=f"{BASE_INTERVIEWS}/list",
    operations={
        "get": {
            "summary": "List interviews",
            "description": "List all interviews for the current user",
            "security": [{"bearerAuth": []}],
            "responses": {
                "200": {
                    "description": "List of interviews",
                    "content": {"application/json": {"schema": {"type": "array", "items": {"$ref": "#/components/schemas/InterviewResponse"}}}},
                },
            },
        },
    },
)

spec.path(
    path=f"{BASE_INTERVIEWS}/{{interview_id}}",
    operations={
        "get": {
            "summary": "Get interview detail",
            "description": "Get interview details by ID",
            "security": [{"bearerAuth": []}],
            "parameters": [
                {"name": "interview_id", "in": "path", "required": True, "schema": {"type": "integer"}},
            ],
            "responses": {
                "200": {"description": "Interview details", "content": {"application/json": {"schema": InterviewResponse}}},
                "404": {"description": "Not found", "content": {"application/json": {"schema": ErrorResponse}}},
            },
        },
    },
)

spec.path(
    path=f"{BASE_INTERVIEWS}/{{interview_id}}/questions",
    operations={
        "get": {
            "summary": "Get interview questions",
            "description": "Get all questions for an interview",
            "security": [{"bearerAuth": []}],
            "parameters": [
                {"name": "interview_id", "in": "path", "required": True, "schema": {"type": "integer"}},
            ],
            "responses": {
                "200": {
                    "description": "List of questions",
                    "content": {"application/json": {"schema": {"type": "array", "items": {"$ref": "#/components/schemas/InterviewQuestionResponse"}}}},
                },
                "404": {"description": "Not found", "content": {"application/json": {"schema": ErrorResponse}}},
            },
        },
    },
)

spec.path(
    path=f"{BASE_CREATE}/create",
    operations={
        "post": {
            "summary": "Create interview",
            "description": "Create a new practice interview",
            "security": [{"bearerAuth": []}],
            "requestBody": {
                "content": {"application/json": {"schema": CreateInterviewRequest}},
                "required": True,
            },
            "responses": {
                "201": {"description": "Interview created", "content": {"application/json": {"schema": InterviewResponse}}},
                "400": {"description": "Validation error", "content": {"application/json": {"schema": ErrorResponse}}},
            },
        },
    },
)

spec.path(
    path=f"{BASE_CREATE}/{{interview_id}}/answer",
    operations={
        "post": {
            "summary": "Submit answer",
            "description": "Submit an answer for an interview question",
            "security": [{"bearerAuth": []}],
            "parameters": [
                {"name": "interview_id", "in": "path", "required": True, "schema": {"type": "integer"}},
            ],
            "requestBody": {
                "content": {"application/json": {"schema": SubmitAnswerRequest}},
                "required": True,
            },
            "responses": {
                "200": {"description": "Answer submitted", "content": {"application/json": {"schema": SuccessResponse}}},
                "400": {"description": "Validation error", "content": {"application/json": {"schema": ErrorResponse}}},
            },
        },
    },
)

spec.path(
    path=f"{BASE_CREATE}/{{interview_id}}/report",
    operations={
        "post": {
            "summary": "Generate report",
            "description": "Generate a report for a completed interview",
            "security": [{"bearerAuth": []}],
            "parameters": [
                {"name": "interview_id", "in": "path", "required": True, "schema": {"type": "integer"}},
            ],
            "responses": {
                "201": {"description": "Report generated", "content": {"application/json": {"schema": ReportResponse}}},
                "400": {"description": "Error", "content": {"application/json": {"schema": ErrorResponse}}},
            },
        },
    },
)

# Register security scheme
spec.components.security_scheme(
    "bearerAuth",
    {"type": "http", "scheme": "bearer", "bearerFormat": "JWT"},
)


def register_docs(app):
    app.register_blueprint(swaggerui_bp)

    @app.route(API_SPEC_URL)
    def swagger_json():
        return jsonify(spec.to_dict())
