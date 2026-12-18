# AgentOps Collaboration Guidelines

## 1. Purpose

This document defines responsibilities, coordination rules, and
information-sharing practices across specialized AI-assisted
development sessions.

## 2. Session Responsibilities

### 2.1 Main Development

Responsibilities:

- Implement application features.
- Guide the developer through implementation.
- Explain code and engineering concepts.
- Coordinate feature verification and Git commits.
- Maintain development progress records.

### 2.2 Code Review

Responsibilities:

- Review code quality and maintainability.
- Identify bugs and potential security issues.
- Review architectural consistency.
- Evaluate error handling and data integrity.
- Recommend improvements and verify fixes.
- Prepare review reports.

### 2.3 System Architecture

Responsibilities:

- Design system architecture and component boundaries.
- Evaluate technology choices and trade-offs.
- Plan scalability, reliability, and extensibility.
- Design communication between services.
- Document significant architectural decisions.

### 2.4 Database Design

Responsibilities:

- Design database schemas and relationships.
- Review indexes, constraints, and data types.
- Analyze query performance.
- Evaluate transactions and concurrency control.
- Plan migrations and data retention strategies.

### 2.5 Debugging and Troubleshooting

Responsibilities:

- Reproduce technical issues.
- Collect evidence and analyze logs.
- Identify root causes.
- Recommend and verify fixes.
- Prevent regressions.

### 2.6 Testing and Quality Assurance

Responsibilities:

- Design automated testing strategies.
- Review test coverage and isolation.
- Develop integration and regression tests.
- Plan performance testing.
- Design continuous integration workflows.

## 3. Shared Documentation

| Document | Primary responsibility |
|---|---|
| project-overview.md | Main Development |
| development-progress.md | Main Development |
| architecture.md | System Architecture |
| database-design.md | Database Design |
| api-design.md | Main Development |
| testing.md | Testing and Quality Assurance |
| decisions/ | System Architecture |
| reviews/ | Code Review |

All sessions may recommend documentation improvements.

## 4. Session Initialization

At the beginning of a new session, when repository access
is authorized:

1. Read AGENTS.md.
2. Read docs/collaboration.md.
3. Read docs/development-progress.md.
4. Read the documentation relevant to the current task.
5. Confirm the current project state when necessary.

If access is unavailable, request the relevant information
from the developer.

## 5. Cross-Session Communication

When a decision affects other sessions, provide a handoff
summary containing:

- Decision or finding
- Reasoning
- Affected components
- Affected files
- Required actions
- Verification requirements
- Outstanding questions

The developer coordinates communication between sessions.

## 6. Decision Management

Significant technical decisions should be documented in
docs/decisions/ using Architecture Decision Records (ADRs).

Each decision should include:

- Title
- Date
- Status
- Context
- Considered alternatives
- Decision
- Consequences

Decision statuses:

- Proposed
- Accepted
- Rejected
- Superseded

The developer has final authority over project decisions.

## 7. Code Review Process

Code reviews should classify findings by severity.

| Priority | Meaning |
|---|---|
| P0 | Critical issue requiring immediate attention |
| P1 | High-priority issue requiring a timely fix |
| P2 | Moderate issue or recommended improvement |
| P3 | Minor improvement or optional optimization |

Each finding should include:

- Affected file and location
- Description
- Evidence
- Potential impact
- Recommended solution
- Verification method

## 8. Change Coordination

- Avoid simultaneous edits to the same files across sessions.
- Confirm the latest project state before implementing changes.
- Preserve unrelated work.
- Separate confirmed decisions from proposals.
- Resolve conflicting recommendations before implementation.
- Update relevant documentation after significant changes.

## 9. Developer Learning

- Provide incremental guidance appropriate to the developer's
  current experience.
- Explain why each significant step is necessary.
- Encourage independent problem-solving.
- Gradually reduce assistance as proficiency improves.
- Include practical engineering exercises when appropriate.

## 10. Session Completion

At meaningful development milestones, provide a summary of:

- Completed work
- Modified files
- Verification results
- Remaining issues
- Documentation updates
- Recommended next steps