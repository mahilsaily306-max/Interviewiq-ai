# Resume Processing Pipeline

```mermaid
flowchart LR
    A["User Uploads<br/>Resume (PDF/DOCX/TXT)"] --> B{"File Type<br/>Validation"}
    B -->|Invalid| C["Return Error<br/>400 Bad Request"]
    B -->|Valid| D["Secure Filename<br/>UUID-based"]
    D --> E["Save to Storage<br/>(Local / S3)"]
    E --> F{"Parse Content"}
    F -->|PDF| G["PyPDF2 Extraction"]
    F -->|DOCX| H["python-docx Extraction"]
    F -->|TXT| I["Plain Text Read"]
    G --> J["Raw Text"]
    H --> J
    I --> J
    J --> K["AI Analysis<br/>(PromptManager)"]
    K --> L["Extract Skills<br/>(JSON Array)"]
    K --> M["Calculate ATS Score<br/>(0-100)"]
    K --> N["Generate Summary"]
    L --> O["Save to Database"]
    M --> O
    N --> O
    O --> P["Return Resume<br/>to User"]
```
