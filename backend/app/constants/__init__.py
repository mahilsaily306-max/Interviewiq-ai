# Interview types
INTERVIEW_TYPES = ["technical", "behavioral", "system_design", "mixed", "hr"]

# Difficulty levels
DIFFICULTY_LEVELS = ["easy", "medium", "hard"]

# Interview statuses
INTERVIEW_STATUSES = ["pending", "in_progress", "completed", "cancelled"]

# User roles
USER_ROLES = ["admin", "user"]

# File types
ALLOWED_FILE_TYPES = {"pdf", "docx", "txt"}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB

# AI defaults
AI_DEFAULT_TEMPERATURE = 0.7
AI_DEFAULT_MAX_TOKENS = 4096
AI_DEFAULT_QUESTIONS_COUNT = 8

# Pagination
DEFAULT_PAGE_SIZE = 20
MAX_PAGE_SIZE = 100

# Auth
MIN_PASSWORD_LENGTH = 8
JWT_EXPIRY_DAYS = 7

# Upload paths
UPLOAD_RESUME_PATH = "resumes"
UPLOAD_REPORT_PATH = "reports"
