# API Reference

All API endpoints return JSON. Authenticated endpoints require a Bearer JWT token:

```
Authorization: Bearer <token>
```

## Authentication

### POST /auth/api/register
Create a new account.

```json
{"email": "user@example.com", "username": "jdoe", "password": "s3cret", "full_name": "Jane Doe"}
```
**Response**: `201` — `{"user": {...}, "token": "..."}`

### POST /auth/api/login
Authenticate and receive a JWT.

```json
{"email": "user@example.com", "password": "s3cret"}
```
**Response**: `200` — `{"user": {...}, "token": "..."}`

## Interviews

### POST /api/interviews/create
Start a new interview.

```json
{"title": "Senior Dev Interview", "type": "technical", "role": "Software Engineer", "company": "Google", "difficulty": "hard"}
```
**Response**: `201` — interview object

### POST /api/interviews/<id>/answer
Submit an answer.

```json
{"question_id": 1, "answer_text": "My answer...", "time_taken": 45}
```

### GET /interviews/api/list
List all interviews for the authenticated user.

### GET /interviews/api/<id>
Get interview details with questions.

### GET /interviews/api/<id>/questions
Get questions and answers for an interview.

## Resumes

### POST /resume/api/upload
Upload a resume file. Multipart form with `file` field. Supports PDF, DOCX, TXT.

**Response**: `201` — resume object

### GET /resume/api/list
List all uploaded resumes.

## Reports

### POST /api/interviews/<id>/report
Generate an AI report for a completed interview.

### GET /reports/api/list
List all reports.

### GET /reports/api/<id>
Get report details.

## Analytics & Profile

### GET /api/analytics
User analytics (interview count, average score, practice time).

### GET /api/me
Current user profile.

## Health

### GET /health
```
{"status": "healthy", "version": "1.0.0"}
```
