# AgentOps System Architecture

## 1. Architecture Overview

AgentOps follows a modular architecture designed to support
AI agent observability, execution analysis, and evaluation.

The current backend follows a layered architecture within
a single application.

The system is expected to evolve incrementally as new
performance, scalability, and reliability requirements emerge.

## 2. Current Architecture

The following architecture reflects the reported implementation
and remains subject to verification during the first code review.

```mermaid
flowchart TD
    A[Swagger UI / API Client]
    B[FastAPI Application]
    C[API Routes]
    D[Pydantic Schemas]
    E[Service Layer]
    F[SQLAlchemy AsyncSession]
    G[PostgreSQL]
    H[Alembic]
    I[Redis]

    A --> B
    B --> C
    C --> D
    C --> E
    E --> F
    F --> G
    H --> G
```

Redis is available in the local development environment.
Application-level Redis integration is planned.

## 3. Repository Structure

```text
AgentOps/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── v1/
│   │   ├── core/
│   │   ├── db/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   ├── migrations/
│   ├── tests/
│   ├── alembic.ini
│   ├── pyproject.toml
│   └── uv.lock
├── frontend/
├── sdk/
├── docs/
├── compose.yaml
├── AGENTS.md
└── README.md
```

## 4. Backend Architecture

### 4.1 API Layer

Location: backend/app/api/

Responsibilities:

- Define HTTP endpoints.
- Receive client requests.
- Manage dependencies.
- Translate business exceptions into HTTP responses.
- Return structured response data.

### 4.2 Schema Layer

Location: backend/app/schemas/

Responsibilities:

- Validate request data.
- Define response structures.
- Enforce field constraints.
- Validate relationships between input fields.
- Support serialization and deserialization.

### 4.3 Service Layer

Location: backend/app/services/

Responsibilities:

- Implement business logic.
- Enforce business rules.
- Coordinate database operations.
- Manage transaction boundaries.
- Handle application-specific exceptions.

### 4.4 Model Layer

Location: backend/app/models/

Responsibilities:

- Define database tables.
- Define relationships between entities.
- Define constraints and indexes.
- Map Python objects to database records.

### 4.5 Database Layer

Location: backend/app/db/

Responsibilities:

- Configure the asynchronous database engine.
- Manage database sessions.
- Provide database dependencies.
- Manage ORM metadata.

### 4.6 Core Layer

Location: backend/app/core/

Responsibilities:

- Manage application configuration.
- Load environment variables.
- Provide shared application settings.

## 5. Request Processing Flow

### Example — Creating a Project

```mermaid
sequenceDiagram
    participant Client
    participant API as FastAPI
    participant Schema as Pydantic
    participant Service as Project Service
    participant ORM as SQLAlchemy
    participant DB as PostgreSQL

    Client->>API: POST /api/v1/projects
    API->>Schema: Validate request
    Schema-->>API: Validated data
    API->>Service: Create project
    Service->>ORM: Add project and commit
    ORM->>DB: Execute INSERT
    DB-->>ORM: Stored record
    ORM-->>Service: Project object
    Service-->>API: Created project
    API-->>Client: 201 Created
```

## 6. Core Data Architecture

The initial domain model consists of three primary entities.

```mermaid
erDiagram
    PROJECT ||--o{ TRACE : contains
    TRACE ||--o{ SPAN : contains
    SPAN o|--o{ SPAN : parent_of
```

### Project

Represents an independent agent application.

### Trace

Represents a complete agent execution within a project.

The combination of project_id and trace_id uniquely
identifies a Trace.

### Span

Represents an individual operation within a Trace.

The combination of project_id, trace_id, and span_id
uniquely identifies a Span.

The parent_span_id field represents the logical hierarchy
between operations.

The parent-child relationship is currently represented
without a self-referencing foreign key to accommodate
out-of-order ingestion.

Detailed database design is maintained in database-design.md.

## 7. Database and Infrastructure

### PostgreSQL

Primary persistent storage for structured application data.

Current responsibilities include storing:

- Projects
- Traces
- Spans

### Redis

Planned responsibilities include:

- Caching
- Background task messaging
- Temporary application state

### Docker Compose

Manages local infrastructure services.

| Service | Image | Host port |
|---|---|---|
| PostgreSQL | postgres:16-alpine | 5432 |
| Redis | redis:7.4-alpine | 6379 |

### Database Migrations

Alembic manages database schema changes and migration history.

## 8. Configuration Management

Application configuration is managed through Pydantic Settings
and environment variables.

| File | Purpose |
|---|---|
| .env | Local Docker Compose configuration |
| backend/.env | Local backend configuration |
| .env.example | Configuration template |

Sensitive configuration must remain outside version control.

## 9. Testing Architecture

The backend testing environment uses:

- pytest
- pytest-asyncio
- HTTPX
- SQLAlchemy
- PostgreSQL

```mermaid
flowchart TD
    A[pytest]
    B[HTTPX AsyncClient]
    C[FastAPI Application]
    D[Dependency Overrides]
    E[Test Database Session]
    F[agentops_test]
    G[Transaction Rollback]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    A --> G
    G --> E
```

Database integration tests use a dedicated test database.

Test sessions use an outer transaction and savepoints
to isolate database changes.

Detailed testing practices are maintained in testing.md.

## 10. Target Architecture

The following diagram describes a proposed future architecture.
Individual components require further design and validation.

```mermaid
flowchart TD
    A[Native Python Agents]
    B[LangGraph Agents]
    C[PraisonAI Agents]

    D[AgentOps SDK]
    E[Telemetry Ingestion]
    F[FastAPI Backend]

    G[PostgreSQL]
    H[Redis]
    I[Celery Workers]

    J[Evaluation Engine]
    K[LLM Providers]

    L[React Dashboard]
    M[Real-time Updates]

    A --> D
    B --> D
    C --> D

    D --> E
    E --> F

    F --> G
    F --> H
    H --> I

    I --> J
    J --> K
    J --> G

    L --> F
    F --> M
    M --> L
```

## 11. Planned System Components

### 11.1 AgentOps SDK

- Capture agent execution data.
- Support automatic and manual instrumentation.
- Integrate with multiple agent frameworks.
- Support asynchronous data transmission.
- Minimize application performance overhead.

### 11.2 Telemetry Ingestion

- Receive execution data from external agents.
- Support OpenTelemetry and OTLP.
- Validate incoming telemetry.
- Handle duplicate and out-of-order records.
- Support batch ingestion.

### 11.3 Background Processing

- Execute asynchronous evaluation tasks.
- Process computationally expensive operations.
- Support task retries and failure handling.
- Generate aggregated performance metrics.

### 11.4 Evaluation Engine

- Manage evaluation datasets.
- Execute evaluation workflows.
- Compare models and prompts.
- Support regression testing.
- Integrate with external LLM providers.

### 11.5 Frontend Dashboard

- Manage projects.
- Explore execution traces.
- Visualize Span hierarchies.
- Display execution timelines.
- Monitor latency and token usage.
- Display evaluation results.

## 12. Architectural Principles

### Separation of Concerns

Keep HTTP handling, business logic, data validation,
and persistence responsibilities clearly separated.

### Data Integrity

Use database constraints, transactions, validation,
and concurrency control to protect data consistency.

### Scalability

Introduce batching, caching, asynchronous processing,
and partitioning when supported by measured requirements.

### Reliability

Design for network failures, retries, duplicate events,
and partial system failures.

### Security

Protect credentials and sensitive execution data.

Enforce authentication, authorization, and project isolation
as the platform evolves.

### Maintainability

Prefer explicit interfaces, consistent conventions,
automated tests, and documented technical decisions.

## 13. Open Architecture Questions

The following decisions require future investigation.

- Should telemetry ingestion use synchronous or asynchronous writes?
- When should background task processing be introduced?
- How should telemetry retries and duplicate events be handled?
- How should large Trace and Span datasets be partitioned?
- How should sensitive input and output data be protected?
- How should multiple projects and users be isolated?
- Should real-time updates use SSE or WebSocket?
- When would independent service deployment become beneficial?
- How should data retention policies be implemented?
- What performance targets should the platform support?

## 14. Architecture Decision Records

Significant architecture decisions should be documented
in docs/decisions/.

Each Architecture Decision Record should describe the
problem, considered alternatives, decision, and consequences.

## 15. Related Documentation

- project-overview.md
- development-progress.md
- database-design.md
- api-design.md
- testing.md
- collaboration.md