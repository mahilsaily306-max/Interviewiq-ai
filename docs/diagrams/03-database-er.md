# Database ER Diagram

```mermaid
erDiagram
    User ||--o{ Resume : owns
    User ||--o{ Interview : conducts
    User ||--o{ Report : receives
    User ||--|| Analytics : has
    User }o--|| Role : belongs_to

    Resume ||--o{ Interview : references
    Interview ||--o{ InterviewQuestion : contains
    InterviewQuestion ||--|| InterviewAnswer : has

    Interview ||--o{ Report : generates

    User {
        int id PK
        string uuid UK
        string email UK
        string username UK
        string password_hash
        string full_name
        text bio
        string avatar_url
        int role_id FK
        bool is_active
        bool is_admin
        datetime created_at
        datetime deleted_at
    }

    Role {
        int id PK
        string name UK
        string description
    }

    Resume {
        int id PK
        int user_id FK
        string original_filename
        string stored_path
        text parsed_text
        text extracted_skills
        int ats_score
        int file_size
        string file_type
        datetime created_at
        datetime deleted_at
    }

    Interview {
        int id PK
        int user_id FK
        int resume_id FK
        string title
        string interview_type
        string role
        string company
        string difficulty
        string status
        int total_questions
        int answered_questions
        float overall_score
        text feedback_json
        int duration_minutes
        datetime created_at
        datetime deleted_at
    }

    InterviewQuestion {
        int id PK
        string uuid UK
        int interview_id FK
        text question_text
        string question_type
        string category
        string difficulty
        int order
    }

    InterviewAnswer {
        int id PK
        string uuid UK
        int question_id FK
        text answer_text
        float score
        text feedback
        text strengths
        text improvements
        text suggested_answer
        int time_taken_seconds
    }

    Report {
        int id PK
        string uuid UK
        int user_id FK
        int interview_id FK
        string title
        text summary
        float overall_score
        text strengths
        text weaknesses
        text recommendations
        text learning_roadmap
        string report_type
        datetime created_at
        datetime deleted_at
    }

    Analytics {
        int id PK
        int user_id FK
        int total_interviews
        int completed_interviews
        float average_score
        int total_practice_time
        string strongest_category
        string weakest_category
        text score_history
    }
```
