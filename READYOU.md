```mermaid
graph TB
    subgraph "User Layer"
        Browser[Chromium Browser]
    end

    subgraph "Client Layer"
        Frontend[React SPA Frontend]
    end

    subgraph "Application Layer"
        API[NestJS REST API]
        WS[Socket.IO Gateway<br/>Real-time]
        BGJobs[Background Services<br/>BullMQ + Cron]
    end

    subgraph "Data Layer"
        DB[(PostgreSQL)]
    end

    subgraph "External Services"
        MailServer[Mail Server<br/>IMAP]
        BlobStorage[Azure Blob Storage]
    end

    Browser -->|HTTPS| Frontend
    Frontend -->|REST API| API
    Frontend -->|WebSocket| WS
    API --> DB
    WS --> DB
    BGJobs --> DB
    API --> BlobStorage
    MailServer --> BGJobs
    BGJobs --> API

    style BGJobs fill:#fff3cd,stroke:#ffc107
```    