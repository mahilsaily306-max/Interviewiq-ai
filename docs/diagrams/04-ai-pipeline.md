# AI Pipeline

```mermaid
sequenceDiagram
    participant User
    participant PromptManager
    participant AIProviderFactory
    participant Provider

    Note over User,Provider: Question Generation
    User->>PromptManager: generate_questions(role, difficulty)
    PromptManager->>PromptManager: Select prompt template
    PromptManager->>AIProviderFactory: get_provider("openai")
    AIProviderFactory->>Provider: create()
    PromptManager->>Provider: generate(prompt)
    Provider-->>PromptManager: Structured response
    PromptManager-->>User: List[Question]

    Note over User,Provider: Answer Evaluation
    User->>PromptManager: evaluate_answer(question, answer)
    PromptManager->>AIProviderFactory: get_provider(config)
    PromptManager->>Provider: generate(eval_prompt)
    Provider-->>PromptManager: Score + Feedback
    PromptManager-->>User: EvaluationResult

    Note over User,Provider: Report Generation
    User->>PromptManager: generate_report(interview_data)
    PromptManager->>AIProviderFactory: get_provider(config)
    PromptManager->>Provider: generate(report_prompt)
    Provider-->>PromptManager: Report with strengths, weaknesses, roadmap
    PromptManager-->>User: Report
```
