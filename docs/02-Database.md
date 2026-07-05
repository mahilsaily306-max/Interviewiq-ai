# Database

## Technology

- **Development**: SQLite (`sqlite:///dev.db`)
- **Testing**: SQLite (`sqlite:///test.db`)
- **Production**: PostgreSQL (set via `DATABASE_URL` env var)
- **Migrations**: Alembic (auto-generated via `flask db migrate`)

## Schema

### users
| Column | Type | Constraints |
|---|---|---|
| id | Integer | PK, auto-increment |
| uuid | String(36) | Unique, public identifier |
| email | String(255) | Unique, indexed |
| username | String(100) | Unique |
| password_hash | String(255) | bcrypt |
| full_name | String(255) | Nullable |
| bio | Text | Nullable |
| avatar_url | String(500) | Nullable |
| role_id | Integer | FK → roles.id |
| is_active | Boolean | Default true |
| is_admin | Boolean | Default false |
| email_verified_at | DateTime | Nullable |
| last_login_at | DateTime | Nullable |
| created_at | DateTime | Auto |
| updated_at | DateTime | Auto |
| deleted_at | DateTime | Nullable (soft delete) |

### resumes
| Column | Type | Constraints |
|---|---|---|
| id | Integer | PK |
| user_id | Integer | FK → users.id |
| original_filename | String(500) | |
| stored_path | String(500) | |
| parsed_text | Text | Extracted content |
| extracted_skills | Text | JSON array |
| ats_score | Integer | 0-100 |
| file_size | Integer | Bytes |
| file_type | String(50) | pdf/docx/txt |
| created_at | DateTime | Auto |
| updated_at | DateTime | Auto |
| deleted_at | DateTime | Nullable |

### interviews
| Column | Type | Constraints |
|---|---|---|
| id | Integer | PK |
| user_id | Integer | FK → users.id |
| resume_id | Integer | FK → resumes.id, nullable |
| title | String(500) | |
| interview_type | String(50) | technical/behavioral/general |
| role | String(255) | Target role |
| company | String(255) | Target company |
| difficulty | String(20) | easy/medium/hard |
| status | String(20) | pending/in_progress/completed |
| total_questions | Integer | |
| answered_questions | Integer | |
| overall_score | Float | 0-100 |
| feedback_json | Text | JSON |
| duration_minutes | Integer | |
| created_at | DateTime | Auto |
| updated_at | DateTime | Auto |
| deleted_at | DateTime | Nullable |

### interview_questions
| Column | Type | Constraints |
|---|---|---|
| id | Integer | PK |
| uuid | String(36) | Unique |
| interview_id | Integer | FK → interviews.id |
| question_text | Text | |
| question_type | String(50) | |
| category | String(100) | |
| difficulty | String(20) | |
| order | Integer | Sort position |
| created_at | DateTime | Auto |

### interview_answers
| Column | Type | Constraints |
|---|---|---|
| id | Integer | PK |
| uuid | String(36) | Unique |
| question_id | Integer | FK, unique (one-to-one) |
| answer_text | Text | User's response |
| score | Float | AI-evaluated |
| feedback | Text | AI feedback |
| strengths | Text | JSON array |
| improvements | Text | JSON array |
| suggested_answer | Text | AI model answer |
| time_taken_seconds | Integer | |
| created_at | DateTime | Auto |
| updated_at | DateTime | Auto |

### reports
| Column | Type | Constraints |
|---|---|---|
| id | Integer | PK |
| uuid | String(36) | Unique |
| user_id | Integer | FK → users.id |
| interview_id | Integer | FK → interviews.id |
| title | String(500) | |
| summary | Text | |
| overall_score | Float | |
| strengths | Text | JSON array |
| weaknesses | Text | JSON array |
| recommendations | Text | JSON array |
| learning_roadmap | Text | JSON array |
| report_type | String(50) | interview/resume |
| created_at | DateTime | Auto |
| updated_at | DateTime | Auto |
| deleted_at | DateTime | Nullable |

### analytics
| Column | Type | Constraints |
|---|---|---|
| id | Integer | PK |
| user_id | Integer | FK → users.id, unique |
| total_interviews | Integer | |
| completed_interviews | Integer | |
| average_score | Float | |
| total_practice_time | Integer | Minutes |
| strongest_category | String(100) | |
| weakest_category | String(100) | |
| score_history | Text | JSON array |
| created_at | DateTime | Auto |
| updated_at | DateTime | Auto |

## Migrations

```bash
cd backend
flask db migrate -m "description"
flask db upgrade
flask db downgrade -1
```

## Relationships

```
User 1──* Resume
User 1──* Interview
User 1──* Report
User 1──1 Analytics

Interview 1──* InterviewQuestion
InterviewQuestion 1──1 InterviewAnswer

Interview 1──1 Report
Resume 1──* Interview
```
