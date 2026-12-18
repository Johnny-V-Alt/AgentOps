# AgentOps Testing Strategy

## 1. Overview

The AgentOps testing strategy aims to ensure functional
correctness, data integrity, reliability, maintainability,
and performance throughout the development lifecycle.

Automated tests should provide confidence when adding
features, fixing bugs, and refactoring existing code.

This document distinguishes current testing capabilities
from planned improvements.

## 2. Testing Objectives

- Verify application behavior.
- Detect regressions.
- Protect database integrity.
- Validate API contracts.
- Verify error handling.
- Test boundary conditions.
- Identify concurrency issues.
- Measure system performance.
- Support automated deployment workflows.

## 3. Testing Technology Stack

| Tool | Purpose | Status |
|---|---|---|
| pytest | Backend testing framework | Implemented |
| pytest-asyncio | Asynchronous testing | Implemented |
| HTTPX | HTTP integration testing | Implemented |
| PostgreSQL | Database integration testing | Implemented |
| SQLAlchemy | Database session management | Implemented |
| pytest-cov | Test coverage analysis | Planned |
| unittest.mock | Dependency mocking | Planned |
| Playwright | End-to-end browser testing | Planned |
| Locust or k6 | Performance testing | Under consideration |
| GitHub Actions | Continuous integration | Planned |

## 4. Testing Levels

### 4.1 Unit Testing

Unit tests verify individual functions or components
in isolation.

Examples:

- Trace identifier validation
- Execution duration calculation
- Token usage calculation
- Cost calculation
- State transition validation
- Evaluation scoring functions

Unit tests should avoid unnecessary database connections,
network requests, and external dependencies.

### 4.2 Integration Testing

Integration tests verify interactions between multiple
application components.

Examples:

- FastAPI endpoints and service functions
- SQLAlchemy and PostgreSQL
- Database transactions and constraints
- Redis and background workers
- SDK data submission and ingestion APIs

The existing Project API tests primarily belong to this
category.

### 4.3 End-to-End Testing

End-to-end tests verify complete user workflows across
the application.

Examples:

- Create a project through the dashboard.
- Submit an agent execution through the SDK.
- Inspect a Trace in the frontend.
- View nested Span details.
- Create an evaluation dataset.
- Execute an evaluation and inspect its results.

Playwright is the planned browser testing framework.

### 4.4 Regression Testing

Regression tests verify that existing behavior remains
correct after application changes.

Confirmed bugs should receive automated regression tests
whenever practical.

Agent behavior regression testing will be managed
separately by the evaluation platform.

### 4.5 Performance Testing

Performance tests evaluate system behavior under
representative workloads.

Future scenarios include:

- High-volume Trace ingestion
- Concurrent Span submissions
- Large execution history queries
- Dashboard analytics requests
- Evaluation job processing
- SDK instrumentation overhead

## 5. Current Testing Architecture

```mermaid
flowchart TD
    A[pytest]
    B[Test Fixtures]
    C[HTTPX AsyncClient]
    D[FastAPI Application]
    E[API Routes]
    F[Service Layer]
    G[SQLAlchemy Test Session]
    H[PostgreSQL Test Database]
    I[Transaction Rollback]

    A --> B
    B --> C
    B --> G
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
    B --> I
    I --> H
```

The testing environment uses FastAPI dependency overrides
to direct participating endpoints to an isolated database
session.

Endpoints that access the application database engine
directly require separate isolation controls.

## 6. Test Directory Structure

### Current Structure

```text
backend/
├── app/
├── tests/
│   ├── conftest.py
│   ├── test_database.py
│   └── test_projects.py
└── pyproject.toml
```

Additional test files should be documented as development
progresses.

### Proposed Future Structure

```text
backend/tests/
├── conftest.py
├── unit/
│   ├── test_validation.py
│   ├── test_duration.py
│   └── test_cost_calculation.py
├── integration/
│   ├── test_database.py
│   ├── test_projects.py
│   ├── test_traces.py
│   ├── test_spans.py
│   └── test_evaluations.py
├── concurrency/
│   ├── test_trace_completion.py
│   └── test_duplicate_ingestion.py
├── migrations/
│   └── test_migrations.py
└── performance/
    └── README.md
```

The proposed structure should be introduced when the
test suite grows sufficiently to justify reorganization.

## 7. Test Environment Configuration

### 7.1 Database Separation

| Environment | Database |
|---|---|
| Development | agentops |
| Automated Testing | agentops_test |

Automated tests must use an isolated test database.

Destructive test operations must never target development
or production databases.

### 7.2 Pytest Configuration

Configuration location: backend/pyproject.toml

```toml
[tool.pytest.ini_options]
asyncio_mode = "auto"
asyncio_default_fixture_loop_scope = "function"
testpaths = ["tests"]
pythonpath = ["."]
```

### 7.3 Test Dependencies

Development dependencies are managed using uv.

The dependency lock file should be committed to version
control to support reproducible test environments.

## 8. Test Fixtures

Shared fixtures are defined in backend/tests/conftest.py.

| Fixture | Responsibility |
|---|---|
| test_engine | Create an isolated asynchronous database engine |
| initialized_db | Verify the database and initialize test tables |
| db_session | Provide a transaction-isolated database session |
| client | Provide an asynchronous HTTP test client |

Additional module-specific fixtures may be defined in
individual test files.

| Fixture | Responsibility |
|---|---|
| created_project | Create a reusable test project |

Fixtures should:

- Have clearly defined responsibilities.
- Avoid hidden dependencies.
- Release resources after execution.
- Remain independent of test execution order.
- Avoid unnecessary shared mutable state.

## 9. Database Test Isolation

### 9.1 Transaction Lifecycle

```mermaid
flowchart TD
    A[Start Test]
    B[Verify Test Database]
    C[Open Database Connection]
    D[Begin Outer Transaction]
    E[Create Session with Savepoints]
    F[Execute Test]
    G[Close Session]
    H[Rollback Outer Transaction]
    I[Release Connection]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
    H --> I
```

### 9.2 Isolation Strategy

The current test suite uses:

- A dedicated PostgreSQL test database
- An outer database transaction
- SQLAlchemy savepoints
- FastAPI dependency overrides
- Automatic rollback during fixture teardown

This strategy allows application-level commits while
preserving the ability to roll back test changes made
through the participating connection.

### 9.3 Isolation Limitations

Additional isolation mechanisms are required for:

- Independent database connections
- Concurrent transactions
- Background workers
- Redis operations
- External service calls
- File system modifications

Concurrent database tests require their own connection
and cleanup strategy.

## 10. Test Writing Conventions

### 10.1 Naming Conventions

Test files:

```text
test_projects.py
test_traces.py
test_spans.py
```

Test functions:

```text
test_create_project
test_get_nonexistent_project
test_update_project
test_delete_project_with_traces
test_create_duplicate_trace
```

Test names should describe the behavior being verified.

### 10.2 Arrange, Act, Assert

Use the AAA pattern when it improves readability.

```python
async def test_create_project(client):
    # Arrange
    payload = {"name": "Test Agent"}

    # Act
    response = await client.post(
        "/api/v1/projects",
        json=payload,
    )

    # Assert
    assert response.status_code == 201
    assert response.json()["name"] == payload["name"]
```

### 10.3 Parameterized Testing

Use parameterized tests when multiple inputs share
the same expected behavior.

```python
import pytest


@pytest.mark.parametrize(
    "limit",
    [0, -1, 101],
)
async def test_invalid_limit(client, limit):
    response = await client.get(
        "/api/v1/projects",
        params={"limit": limit},
    )

    assert response.status_code == 422
```

### 10.4 Assertion Guidelines

Assertions should verify meaningful behavior.

Depending on the scenario, verify:

- HTTP status codes
- Response data
- Field values and types
- Database persistence
- Error details
- Unchanged fields during partial updates
- Absence of unintended side effects
- Resource ownership and access restrictions

## 11. Current Test Inventory

The last reported test execution contained 22 passing tests.

| Category | Test Cases |
|---|---:|
| Database connection | 1 |
| Project creation | 1 |
| Project listing | 1 |
| Project pagination | 1 |
| Invalid pagination parameters | 3 |
| Project detail retrieval | 1 |
| Nonexistent project retrieval | 1 |
| Invalid project identifiers | 2 |
| Valid partial updates | 3 |
| Invalid partial updates | 4 |
| Nonexistent project update | 1 |
| Project deletion | 1 |
| Nonexistent project deletion | 1 |
| Foreign key conflict protection | 1 |
| Total | 22 |

This inventory should be reconciled with the current
test suite during the first comprehensive review.

Passing tests do not establish complete test coverage.

## 12. API Testing Checklist

Every API endpoint should be evaluated against applicable
test categories.

### Successful Operations

- [ ] Valid request
- [ ] Expected HTTP status
- [ ] Correct response structure
- [ ] Correct persisted data
- [ ] Expected side effects

### Input Validation

- [ ] Missing required fields
- [ ] Invalid data types
- [ ] Invalid identifiers
- [ ] Empty strings
- [ ] Whitespace-only strings
- [ ] Maximum field lengths
- [ ] Invalid numeric boundaries
- [ ] Invalid timestamps

### Business Logic

- [ ] Missing resources
- [ ] Duplicate resources
- [ ] Invalid state transitions
- [ ] Foreign key conflicts
- [ ] Partial updates
- [ ] Concurrent modifications

### Security and Isolation

- [ ] Unauthenticated requests
- [ ] Unauthorized access
- [ ] Cross-project resource access
- [ ] Sensitive information exposure
- [ ] Request size restrictions

## 13. Trace Testing Plan

### Trace Creation

- [ ] Create a valid Trace.
- [ ] Generate a Trace identifier automatically.
- [ ] Accept a valid client-provided Trace identifier.
- [ ] Reject duplicate Trace identifiers within a project.
- [ ] Allow the same Trace identifier in different projects.
- [ ] Reject invalid Trace identifiers.
- [ ] Reject all-zero Trace identifiers.
- [ ] Reject nonexistent projects.

### Trace Lifecycle

- [ ] Complete a running Trace.
- [ ] Mark a Trace as failed.
- [ ] Cancel a running Trace.
- [ ] Reject repeated completion.
- [ ] Reject invalid terminal states.
- [ ] Reject end times earlier than start times.
- [ ] Require error messages for failed executions.
- [ ] Prevent modification of completed Traces.
- [ ] Verify execution duration calculations.

### Trace Queries

- [ ] List Traces belonging to a project.
- [ ] Filter by execution status.
- [ ] Filter by time range.
- [ ] Filter by agent version.
- [ ] Verify pagination.
- [ ] Verify deterministic sorting.
- [ ] Retrieve Trace details.
- [ ] Verify project-level query isolation.

## 14. Span Testing Plan

- [ ] Create a root Span.
- [ ] Create a child Span.
- [ ] Create multiple nested Spans.
- [ ] Reject duplicate Span identifiers.
- [ ] Reject nonexistent parent Traces.
- [ ] Reject self-referencing Spans.
- [ ] Handle out-of-order Span arrival.
- [ ] Detect circular parent relationships.
- [ ] Verify Span hierarchy reconstruction.
- [ ] Verify token usage recording.
- [ ] Verify execution cost calculations.

## 15. Concurrency Testing

Concurrent operations require testing with independent
database sessions and connections.

Planned scenarios include:

- Multiple requests creating the same Trace.
- Multiple requests finishing the same Trace.
- Conflicting Trace state transitions.
- Concurrent project deletion and Trace creation.
- Concurrent Span ingestion.

Tests should verify:

- Expected final database state
- Transaction isolation
- Duplicate prevention
- Lock behavior
- Failure handling
- Absence of unintended data loss

## 16. Database Migration Testing

Migration testing should include:

- Applying all migrations to an empty test database.
- Upgrading from a previous schema version.
- Reviewing generated SQL and schema changes.
- Verifying indexes and constraints.
- Testing downgrade behavior where supported.
- Checking compatibility with existing data.

Migration tests must use an isolated database environment.

ORM table creation alone does not verify Alembic migrations.

## 17. Mocking External Dependencies

External dependencies should be replaced with controlled
test doubles when appropriate.

Potential dependencies include:

- LLM providers
- External HTTP APIs
- Embedding services
- Vector databases
- Background task queues

Routine automated tests should avoid paid model requests
and uncontrolled external network dependencies.

Dedicated live integration tests should be explicitly
configured and separated from the default test suite.

## 18. Test Coverage

Coverage analysis is planned using pytest-cov.

Proposed initial targets:

| Component | Target |
|---|---:|
| Core business services | 90% |
| API routes | 85% |
| Schema validation | 90% |
| Overall backend | 80% |

These are proposed engineering targets.
They have not been measured or adopted as mandatory gates.

Line coverage and branch coverage should both be evaluated.

Critical business behavior requires explicit test cases
regardless of the overall coverage percentage.

## 19. Performance Testing

Future performance testing should measure:

| Metric | Description |
|---|---|
| Throughput | Requests processed per second |
| Average latency | Mean request duration |
| P50 latency | Median request duration |
| P95 latency | 95th percentile request duration |
| P99 latency | 99th percentile request duration |
| Error rate | Proportion of failed requests |
| CPU usage | Processor utilization |
| Memory usage | Application memory consumption |
| Database connections | Active database connections |
| SDK overhead | Additional agent execution overhead |

Representative workloads and performance targets should
be defined before establishing performance gates.

## 20. Continuous Integration

Planned GitHub Actions workflow:

```mermaid
flowchart TD
    A[Push or Pull Request]
    B[Install Dependencies]
    C[Start Test Infrastructure]
    D[Run Static Analysis]
    E[Verify Database Migrations]
    F[Run Automated Tests]
    G[Generate Coverage Report]
    H[Publish CI Results]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
```

The CI environment should use isolated services and
dedicated test credentials.

Production credentials must not be required for routine
automated tests.

## 21. Common Testing Commands

Run commands from the backend directory.

### Run All Tests

```bash
uv run pytest
```

### Run Tests with Detailed Output

```bash
uv run pytest -v
```

### Run a Specific Test File

```bash
uv run pytest tests/test_projects.py -v
```

### Run a Specific Test Function

```bash
uv run pytest tests/test_projects.py::test_create_project -v
```

### Run Tests Matching a Keyword

```bash
uv run pytest -k "delete" -v
```

### Stop After the First Failure

```bash
uv run pytest -x
```

### Run Previously Failed Tests

```bash
uv run pytest --lf
```

### Collect Tests Without Running Them

```bash
uv run pytest --collect-only -q
```

## 22. Definition of Done

A feature should be considered ready for integration when
applicable requirements have been satisfied.

- [ ] Implementation is complete.
- [ ] Acceptance criteria are satisfied.
- [ ] Input validation is implemented.
- [ ] Expected errors are handled.
- [ ] Relevant automated tests are included.
- [ ] Existing tests remain successful.
- [ ] Database changes have been reviewed.
- [ ] Security implications have been considered.
- [ ] Documentation is updated.
- [ ] Remaining risks are documented.

## 23. Open Testing Questions

- Which operations require dedicated concurrency tests?
- How should asynchronous background workers be isolated?
- How should Redis state be reset between tests?
- How should large telemetry datasets be generated?
- How should nondeterministic model outputs be evaluated?
- Which coverage thresholds should be enforced in CI?
- How should performance regressions be detected?
- How should database migration compatibility be verified?

## 24. Related Documentation

- project-overview.md
- architecture.md
- database-design.md
- api-design.md
- development-progress.md
- collaboration.md
- reviews/