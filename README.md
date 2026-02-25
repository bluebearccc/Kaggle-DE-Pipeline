```mermaid
graph LR
    subgraph "Input"
        EmailIn[Incoming Email<br/>Customer Requests]
    end

    subgraph "Order Intake Module"
        Intake[ORDER INTAKE MODULE<br/>Receives customer requests via email]
    end

    subgraph "Order Processing System"
        Validation[VALIDATION LOGIC]
        Scheduling[SCHEDULING ENGINE]
        Unlabeled[Unlabeled Component]
        Fulfillment[FULFILLMENT ORCHESTRATOR]

        Validation --> Scheduling
        Validation --> Unlabeled
        Scheduling --> Fulfillment
        Unlabeled --> Fulfillment
    end

    subgraph "Data Storage"
        Database[(DATABASE<br/>SQL/NoSQL)]
        DocRepo[DOCUMENT REPOSITORY]
        BlobStorage[Azure Blob Storage<br/>Stores data & documents]

        DocRepo --> BlobStorage
    end


    EmailIn --> Intake
    Intake --> Validation
    Intake --> Scheduling

    Validation -.-> Database
    Unlabeled -.-> Database
    Fulfillment -.-> DocRepo

    Fulfillment --> Notification
    Notification --> EmailOut

    style EmailIn fill:#e1f5ff
    style EmailOut fill:#e1f5ff
    style BlobStorage fill:#0078d4,color:#fff
    style Database fill:#f0f0f0
    style DocRepo fill:#f0f0f0
```