# Deployment Architecture

```mermaid
graph TB
    subgraph GitHub["GitHub Repository"]
        Code["Source Code"]
        Actions["GitHub Actions"]
    end

    subgraph Render["Render Platform"]
        WebService["Web Service<br/>Gunicorn + Flask"]
        Cron["Cron Jobs<br/>(Scheduled Tasks)"]
    }

    subgraph Database["Data Stores"]
        PG[("PostgreSQL<br/>(Render Managed)")]
        RedisDB[("Redis<br/>(Upstash / Render)")]
    end

    subgraph Storage["File Storage"]
        Local["Local Filesystem"]
        S3[("S3-Compatible<br/>(Cloudinary / R2)")]
    end

    subgraph External["External Services"]
        OpenAI["OpenAI API"]
        Gemini["Gemini API"]
        OpenRouter["OpenRouter API"]
        Mail["SMTP / SendGrid"]
    end

    subgraph Monitoring["Monitoring"]
        Logs["Render Logs"]
        Health["/health Endpoint"]
    end

    subgraph Vercel["Vercel (Future)"]
        NextJS["Next.js Frontend"]
    end

    GitHub -->|Push to main| Actions
    Actions -->|Auto-deploy| Render
    WebService --> PG
    WebService --> RedisDB
    WebService --> Local
    WebService --> S3
    WebService --> OpenAI
    WebService --> Gemini
    WebService --> OpenRouter
    WebService --> Mail
    WebService --> Monitoring
    Vercel -->|API Calls| WebService

    style WebService fill:#4a90d9,color:#fff
    style PG fill:#336791,color:#fff
    style RedisDB fill:#dc382d,color:#fff
```
