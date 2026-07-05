# Authentication Flow

```mermaid
sequenceDiagram
    participant Client
    participant Flask
    participant Middleware
    participant AuthService
    participant Database

    Note over Client,Database: Registration
    Client->>Flask: POST /auth/api/register
    Flask->>Middleware: JSON body
    Middleware->>AuthService: register(email, password)
    AuthService->>Database: Check uniqueness
    AuthService->>Database: INSERT user (bcrypt hash)
    AuthService-->>Middleware: User + JWT token
    Middleware-->>Flask: 201 Created
    Flask-->>Client: {"user": ..., "token": "..."}

    Note over Client,Database: Login
    Client->>Flask: POST /auth/api/login
    Flask->>Middleware: JSON body
    Middleware->>AuthService: login(email, password)
    AuthService->>Database: SELECT user by email
    AuthService->>AuthService: bcrypt.verify(password, hash)
    AuthService-->>Middleware: User + JWT token
    Middleware-->>Flask: 200 OK
    Flask-->>Client: {"user": ..., "token": "..."}

    Note over Client,Database: Authenticated Request
    Client->>Flask: GET /api/analytics (Authorization: Bearer <token>)
    Flask->>Middleware: jwt_required decorator
    Middleware->>Middleware: Decode + verify JWT
    Middleware->>Middleware: Set g.current_api_user
    Middleware->>Handler: Process request
    Handler-->>Middleware: JSON response
    Middleware-->>Flask: Response
    Flask-->>Client: {"total_interviews": ...}
```
