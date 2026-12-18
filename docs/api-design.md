# AgentOps API Design Guidelines

## 1. Overview

AgentOps provides HTTP APIs for managing projects, collecting
agent execution data, analyzing performance, and running
evaluations.

The API follows resource-oriented REST design principles.

This document describes existing API behavior and proposed
standards for future development.

## 2. API Versioning

The current API version is v1.

Base path:

```text
/api/v1
```

Example endpoints:

```http
GET /api/v1/projects
POST /api/v1/projects
GET /api/v1/projects/{project_id}
```

Breaking API changes should be evaluated for a new major
API version.

Backward-compatible additions may be introduced within
the current version.

## 3. URL Naming Conventions

### General Rules

- Use lowercase resource names.
- Use plural nouns for collections.
- Use hyphens for multi-word URL segments.
- Use snake_case for path parameter names.
- Avoid unnecessary nesting.
- Maintain consistent trailing slash behavior.

### Resource Examples

```text
/api/v1/projects
/api/v1/projects/{project_id}
/api/v1/projects/{project_id}/traces
/api/v1/projects/{project_id}/traces/{trace_id}
/api/v1/datasets
/api/v1/evaluations
```

### Resource Actions

Explicit action endpoints may be used for domain operations
that involve controlled state transitions.

Example:

```http
POST /api/v1/projects/{project_id}/traces/{trace_id}/finish
```

## 4. HTTP Methods

| Method | Purpose |
|---|---|
| GET | Retrieve resources |
| POST | Create resources or execute domain actions |
| PUT | Replace a resource |
| PATCH | Partially update a resource |
| DELETE | Delete a resource |

GET requests should not modify application state.

Partial updates should preserve fields omitted by the client.

## 5. Current API Inventory

The following inventory reflects reported development progress.
Endpoint availability should be verified against the application
and its generated OpenAPI specification.

### 5.1 Health Checks

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /health | Application health |
| GET | /health/db | Database connectivity |

### 5.2 Project Management

Base path: `/api/v1/projects`

| Method | Relative Path | Purpose | Success |
|---|---|---|---|
| POST | Collection root | Create project | 201 |
| GET | Collection root | List projects | 200 |
| GET | /{project_id} | Retrieve project | 200 |
| PATCH | /{project_id} | Update project | 200 |
| DELETE | /{project_id} | Delete project | 204 |

### 5.3 Trace Management

Base path: `/api/v1/projects/{project_id}/traces`

| Method | Relative Path | Purpose | Status |
|---|---|---|---|
| POST | Collection root | Create Trace | Reported implemented |
| POST | /{trace_id}/finish | Finish Trace | Pending verification |
| GET | Collection root | List Traces | In development |
| GET | /{trace_id} | Retrieve Trace | Pending verification |

### 5.4 Planned API Modules

- Span management
- Telemetry ingestion
- Dataset management
- Evaluation management
- Prompt management
- Model management
- Usage analytics
- API key management
- Authentication and authorization

## 6. Request Design

### 6.1 Content Type

JSON request bodies should use:

```http
Content-Type: application/json
```

### 6.2 Field Naming

JSON request and response fields use snake_case.

```json
{
  "project_id": "550e8400-e29b-41d4-a716-446655440000",
  "agent_version": "1.0.0",
  "started_at": "2026-12-17T10:00:00Z"
}
```

### 6.3 Path Parameters

Path parameters identify individual resources or their parents.

```http
GET /api/v1/projects/{project_id}
```

### 6.4 Query Parameters

Query parameters control filtering, sorting, and pagination.

```http
GET /api/v1/projects?offset=0&limit=20
```

### 6.5 Request Body

Request bodies contain resource data or operation parameters.

Example project creation request:

```json
{
  "name": "Customer Support Agent",
  "description": "An AI-powered customer support agent."
}
```

### 6.6 Input Validation

Use Pydantic schemas to validate:

- Required fields
- Data types
- String length
- Identifier formats
- Numeric boundaries
- Timezone-aware timestamps
- Cross-field constraints

Unknown request fields should be handled according to the
documented behavior of each endpoint.

## 7. Response Design

### 7.1 Single Resource

Return a JSON object representing the requested resource.

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "name": "Customer Support Agent",
  "description": "An AI-powered customer support agent.",
  "created_at": "2026-12-17T10:00:00Z",
  "updated_at": "2026-12-17T10:00:00Z"
}
```

### 7.2 Collection Response

The current Project listing endpoint returns a JSON array.

```json
[
  {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "name": "Customer Support Agent",
    "description": "An AI-powered customer support agent.",
    "created_at": "2026-12-17T10:00:00Z",
    "updated_at": "2026-12-17T10:00:00Z"
  }
]
```

An empty collection returns an empty array.

```json
[]
```

### 7.3 Empty Response

Successful deletion returns HTTP 204 without a response body.

### 7.4 Proposed Pagination Response

Future collection endpoints may provide pagination metadata.

```json
{
  "items": [],
  "total": 120,
  "offset": 0,
  "limit": 20
}
```

This example illustrates the proposed response structure.

Changing an existing array response to an object is a breaking
change and requires a compatibility strategy.

## 8. HTTP Status Codes

| Code | Meaning | Typical Usage |
|---|---|---|
| 200 | OK | Successful retrieval or update |
| 201 | Created | Resource creation |
| 202 | Accepted | Background processing accepted |
| 204 | No Content | Successful deletion |
| 400 | Bad Request | Invalid request semantics |
| 401 | Unauthorized | Missing or invalid credentials |
| 403 | Forbidden | Insufficient permissions |
| 404 | Not Found | Resource does not exist |
| 409 | Conflict | Resource state or uniqueness conflict |
| 422 | Unprocessable Content | Request validation failure |
| 429 | Too Many Requests | Rate limit exceeded |
| 500 | Internal Server Error | Unexpected server failure |
| 503 | Service Unavailable | Temporary service unavailability |

Some status codes are reserved for planned functionality.

## 9. Error Handling

### 9.1 Resource Not Found

```json
{
  "detail": "Project not found"
}
```

HTTP status: 404.

### 9.2 Resource Conflict

```json
{
  "detail": "Trace already exists in this project"
}
```

HTTP status: 409.

### 9.3 Validation Error

```json
{
  "detail": [
    {
      "type": "greater_than_equal",
      "loc": ["query", "limit"],
      "msg": "Input should be greater than or equal to 1",
      "input": 0,
      "ctx": {
        "ge": 1
      }
    }
  ]
}
```

HTTP status: 422.

### 9.4 Exception Handling Principles

- Translate domain exceptions into appropriate HTTP responses.
- Return clear and actionable error messages.
- Avoid exposing database errors or stack traces.
- Avoid including credentials and sensitive inputs in responses.
- Log unexpected exceptions with appropriate context.
- Preserve the original exception for internal troubleshooting.

### 9.5 Proposed Structured Error Format

A standardized error format may be introduced in a future
version.

```json
{
  "error": {
    "code": "TRACE_ALREADY_FINISHED",
    "message": "Trace has already finished",
    "request_id": "example-request-id"
  }
}
```

This format requires compatibility review before adoption.

## 10. Pagination

The current Project API uses offset-based pagination.

| Parameter | Type | Default | Constraints |
|---|---|---|---|
| offset | Integer | 0 | Minimum 0 |
| limit | Integer | 20 | Minimum 1, maximum 100 |

Example:

```http
GET /api/v1/projects?offset=20&limit=20
```

Pagination queries should use deterministic ordering.

The current Project listing uses creation time and project ID
as sorting fields.

Cursor-based pagination should be evaluated for large
execution datasets.

## 11. Filtering and Sorting

Proposed Trace query parameters include:

| Parameter | Purpose |
|---|---|
| status | Filter by execution status |
| agent_version | Filter by agent version |
| start_time | Filter by earliest execution time |
| end_time | Filter by latest execution time |
| min_duration_ms | Minimum execution duration |
| max_duration_ms | Maximum execution duration |
| sort_by | Select sorting field |
| sort_order | Select ascending or descending order |

Example of a proposed query:

```http
GET /api/v1/projects/{project_id}/traces?status=failed&limit=20
```

Filtering and sorting rules should:

- Validate supported fields.
- Define inclusive and exclusive time boundaries.
- Restrict maximum response sizes.
- Use safe parameterized database queries.
- Avoid unrestricted dynamic SQL expressions.

## 12. Identifiers

| Identifier | Format |
|---|---|
| Project ID | UUID |
| Trace ID | 32 lowercase hexadecimal characters |
| Span ID | 16 lowercase hexadecimal characters |

Trace and Span identifiers are designed for compatibility
with OpenTelemetry representations.

Trace identifiers are scoped to a project.

Span identifiers are scoped to a project and Trace.

All-zero Trace and Span identifiers should be rejected
by ingestion APIs.

## 13. Timestamp and Duration Conventions

Timestamps should use ISO 8601-compatible representations
with explicit timezone information.

Example:

```text
2026-12-17T10:30:00Z
```

UTC is the preferred timezone for API responses.

Duration values should explicitly identify their units.

```json
{
  "duration_ms": 1250
}
```

## 14. Trace Lifecycle API

### 14.1 Create Trace

```http
POST /api/v1/projects/{project_id}/traces
```

Example request:

```json
{
  "name": "Order Status Inquiry",
  "agent_version": "1.0.0",
  "input_data": {
    "user_message": "Where is my order?",
    "order_id": "ORD-10086"
  }
}
```

Expected initial status:

```text
running
```

### 14.2 Finish Trace

Intended endpoint:

```http
POST /api/v1/projects/{project_id}/traces/{trace_id}/finish
```

Successful execution:

```json
{
  "status": "completed",
  "output_data": {
    "message": "Your order has been shipped."
  }
}
```

Failed execution:

```json
{
  "status": "failed",
  "error_message": "Order service timed out"
}
```

Cancelled execution:

```json
{
  "status": "cancelled"
}
```

### 14.3 Business Rules

- New Traces start in the running state.
- Terminal states are completed, failed, and cancelled.
- Failed Traces require an error message.
- Completed Traces cannot contain an error message.
- End time cannot precede start time.
- Finished Traces should reject conflicting updates.

These rules should be verified through automated tests.

## 15. Authentication and Authorization

Status: Planned

Future authentication mechanisms may include:

- API keys for SDK ingestion
- User authentication for dashboard access
- Project membership validation
- Role-based access control

Every protected resource should enforce authorization.

Possession of a project identifier does not establish
permission to access that project.

## 16. Rate Limiting

Status: Planned

Rate limiting should consider:

- Requests per API key
- Requests per project
- Telemetry ingestion volume
- Maximum batch size
- Maximum request body size
- Expensive analytical queries

Rate-limited requests should return HTTP 429.

## 17. Idempotency and Retry Handling

Future ingestion APIs should account for:

- Network timeouts
- Client retries
- Duplicate events
- Partial batch failures
- Concurrent submissions
- Out-of-order delivery

The existing Trace creation endpoint rejects duplicate
identifiers with HTTP 409.

A consistent retry policy should be defined before
releasing the SDK.

## 18. API Documentation

FastAPI provides automatically generated API documentation.

| Interface | Path |
|---|---|
| Swagger UI | /docs |
| ReDoc | /redoc |
| OpenAPI Specification | /openapi.json |

Public endpoints should document:

- Request parameters
- Request body
- Response schema
- Success status codes
- Expected error responses
- Authentication requirements
- Example requests and responses

## 19. API Testing Requirements

Each endpoint should include appropriate tests for:

- Successful requests
- Invalid input
- Missing resources
- Boundary conditions
- Resource conflicts
- Authorization failures when applicable
- Database integrity
- Concurrent updates when applicable

## 20. API Design Review Checklist

- [ ] HTTP method matches the operation.
- [ ] URL follows naming conventions.
- [ ] Request schema is defined.
- [ ] Response schema is defined.
- [ ] Input validation is complete.
- [ ] Failure scenarios are documented.
- [ ] Pagination is bounded where applicable.
- [ ] Sensitive information is protected.
- [ ] Authorization requirements are defined.
- [ ] Automated tests cover important behavior.
- [ ] Backward compatibility is considered.

## 21. Open API Design Questions

- Should all collection endpoints return pagination metadata?
- Should high-volume endpoints use cursor-based pagination?
- Should error responses use standardized error codes?
- How should batch ingestion report partial failures?
- How should SDK authentication and key rotation work?
- Should API requests support idempotency keys?
- How should API deprecation be communicated?
- How should real-time execution updates be delivered?

## 22. Related Documentation

- project-overview.md
- architecture.md
- database-design.md
- testing.md
- collaboration.md
- decisions/