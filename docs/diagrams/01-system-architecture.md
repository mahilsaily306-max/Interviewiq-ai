# System Architecture

```mermaid
graph TB
    subgraph Client["Client Layer"]
        Browser["Web Browser<br/>(Bootstrap 5 Dark Theme)"]
        Postman["API Clients<br/>(Postman / cURL)"]
        Frontend["Next.js Frontend<br/>(Coming Soon)"]
    end

    subgraph CDN["CDN & Load Balancer"]
        Render["Render<br/>(Web Server)"]
        Nginx["Nginx<br/>(Reverse Proxy)"]
    end

    subgraph App["Application Layer"]
        Flask["Flask App<br/>(Gunicorn WSGI)"]
        Middleware["Middleware<br/>Auth · Rate Limit · Logging · Request ID"]
        WebRoutes["Web Routes<br/>(Jinja2 Templates)"]
        APIRoutes["API Routes<br/>(JSON Endpoints)"]
    end

    subgraph Services["Service Layer"]
        Auth["Auth Service"]
        Resume["Resume Service"]
        Interview["Interview Service"]
        Report["Report Service"]
        Analytics["Analytics Service"]
        AI["AI Service<br/>(PromptManager)"]
    end

    subgraph Data["Data Layer"]
        PostgreSQL[("PostgreSQL<br/>(Production)")]
        SQLite[("SQLite<br/>(Development)")]
        Redis[("Redis<br/>(Cache + Queue)")]
        Storage[("File Storage<br/>(Local / S3)")]
    end

    subgraph AIProviders["AI Provider Layer"]
        OpenAI["OpenAI<br/>GPT-4o"]
        Gemini["Gemini<br/>Gemini 2.0 Flash"]
        OpenRouter["OpenRouter<br/>(Multi-Model)"]
    end

    Client --> CDN
    CDN --> App
    Flask --> Middleware
    Middleware --> WebRoutes
    Middleware --> APIRoutes
    WebRoutes --> Services
    APIRoutes --> Services
    Services --> Data
    AI --> AIProviders
    Services --> AI
    Frontend --> APIRoutes
```
