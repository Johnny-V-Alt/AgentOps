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

## 11. Proactive Task Routing

Each specialized session is responsible for identifying
when a task requires expertise from another session.

The developer should receive proactive routing
recommendations whenever appropriate.

Before recommending a handoff, consider:

- Task complexity
- Technical risk
- Required expertise
- Impact on other components
- Existing architectural decisions
- Expected benefits of a specialized review
- Additional coordination and resource costs

Routine tasks should remain within the current session
when they can be handled effectively.

Avoid unnecessary context switching.

## 12. Session Routing Rules

### 00 — Documentation and Coordination

Route tasks here when they involve:

- Shared documentation management
- Cross-session coordination
- Development roadmap planning
- Conflicting technical recommendations
- Collaboration workflow improvements
- Project-wide progress synchronization

### 01 — Main Development

Use this session as the default development workspace.

Responsibilities include:

- Daily feature implementation
- Incremental programming guidance
- Routine development questions
- Basic debugging
- Feature verification
- Git commits
- Implementation of accepted technical decisions

### 02 — System Architecture

Recommend a handoff when:

- Introducing a new major technology
- Introducing a new infrastructure component
- Changing application architecture
- Designing communication between components
- Designing background processing
- Evaluating scalability requirements
- Designing distributed processing
- Making significant cross-component decisions
- Introducing new authentication architecture
- Evaluating major technical alternatives

### 03 — Database Design

Recommend a handoff when:

- Designing complex database relationships
- Introducing significant schema changes
- Designing composite keys and constraints
- Changing transaction boundaries
- Evaluating concurrency control
- Optimizing database queries
- Investigating database execution plans
- Designing high-volume data storage
- Planning partitioning or archival strategies
- Designing usage and cost aggregation

### 04 — Code Review

Recommend a handoff when:

- A major feature or business module is completed
- A significant architectural change is implemented
- A substantial refactoring is proposed
- A sensitive security-related feature is implemented
- Complex concurrency logic is introduced
- A major database migration is prepared
- A release milestone is approaching
- Previously identified defects require independent review

### 05 — Testing and Quality Assurance

Recommend a handoff when:

- Designing comprehensive automated tests
- Reviewing test coverage
- Designing concurrency tests
- Designing performance tests
- Testing complex business rules
- Introducing new testing infrastructure
- Implementing end-to-end testing
- Establishing continuous integration
- Verifying system reliability

### 06 — Debugging and Troubleshooting

Recommend a handoff when:

- The root cause of an error remains unclear
- Initial troubleshooting does not resolve the issue
- Multiple application components are involved
- A failure is intermittent
- Unexpected data loss occurs
- Application performance deteriorates
- Database locking or concurrency issues occur
- A failure is difficult to reproduce
- Development and test environments behave differently

## 13. Reasoning Effort Recommendations

Sessions should recommend reasoning effort according
to task complexity when a change would be useful.

| Task | Recommended Effort |
|---|---|
| Routine commands | Medium |
| Basic feature implementation | Medium |
| Simple code explanations | Medium |
| Standard CRUD development | Medium |
| Complex business logic | High |
| Database schema design | High or Extra High |
| Architecture decisions | Extra High |
| Concurrency analysis | High or Extra High |
| Comprehensive code review | Extra High |
| Test architecture design | High |
| Complex debugging | High or Extra High |
| Documentation maintenance | Medium or High |

These recommendations are advisory.

Consider resource consumption, response time, and
the complexity of the actual task.

Recommend lowering reasoning effort when a complex
task has concluded and routine work resumes.

## 14. Handoff Procedure

When a specialized handoff is recommended:

1. Explain why the handoff is useful.
2. Identify the destination session.
3. Recommend an appropriate reasoning effort.
4. Identify the current development checkpoint.
5. Explain what work can continue independently.
6. Generate a complete, copyable handoff message.
7. Identify the expected deliverables.
8. Explain how to resume the original task.

Avoid requiring the developer to reconstruct existing
technical context manually.

## 15. Standard Handoff Template

Use the following structure for cross-session handoffs.

### Handoff Information

- Handoff ID
- Source session
- Destination session
- Date
- Priority
- Recommended reasoning effort

### Background

Summarize the current feature and relevant project context.

### Current Progress

Describe completed work and verified behavior.

### Problem or Decision

Describe the specific issue that requires assistance.

### Relevant Files

List affected files and relevant shared documentation.

### Technical Constraints

Describe existing requirements, limitations, dependencies,
and decisions that should be preserved.

### Available Evidence

Provide relevant code excerpts, logs, test results,
and confirmed observations.

Remove sensitive information.

### Requested Deliverables

Specify the analysis, decision, implementation guidance,
or verification result expected from the destination session.

### Acceptance Criteria

Describe how the handoff task will be considered complete.

### Return Instructions

Identify the session that should receive the result
and the development checkpoint to resume.

## 16. Handoff Response Template

After completing a specialized task, provide a concise,
copyable response for the originating session.

Include:

- Handoff ID
- Task summary
- Findings
- Recommended solution
- Decision status
- Supporting evidence
- Affected components
- Required implementation steps
- Required verification
- Documentation updates
- Remaining risks
- Outstanding questions
- Recommended next action

Clearly identify proposals that require developer approval.

## 17. Task Resumption

Before transferring a task, preserve the current
development checkpoint.

Record:

- Current phase
- Current feature
- Current step
- Completed changes
- Pending changes
- Relevant files
- Last verified test result
- Relevant Git commit when available
- Next intended action

When the developer returns with a handoff response:

1. Review the returned recommendations.
2. Check compatibility with the current implementation.
3. Identify any conflicting decisions.
4. Confirm the selected approach.
5. Resume from the recorded checkpoint.

Do not repeat previously completed work without a reason.

## 18. Review Checkpoints

Recommend a comprehensive code review at significant
development milestones.

Planned review checkpoints:

- [ ] Initial backend infrastructure and Project management
- [ ] Trace lifecycle and query management
- [ ] Span management
- [ ] SDK implementation
- [ ] Telemetry ingestion
- [ ] Background processing
- [ ] Frontend integration
- [ ] Evaluation platform
- [ ] Authentication and authorization
- [ ] Production readiness

Additional reviews may be recommended when technical
risk justifies them.

Routine feature development does not require a comprehensive
review after every individual change.

## 19. Decision Conflict Resolution

When recommendations from different sessions conflict:

1. Identify the conflicting recommendations.
2. Identify their assumptions and supporting evidence.
3. Compare their advantages and disadvantages.
4. Evaluate implementation and maintenance costs.
5. Identify the impact on existing components.
6. Escalate unresolved conflicts to the coordination session.
7. Present the alternatives to the developer.

The developer retains final decision authority.

Record accepted significant decisions in docs/decisions/.

## 20. Documentation Synchronization

At significant milestones, identify whether the following
documents require updates:

- development-progress.md
- architecture.md
- database-design.md
- api-design.md
- testing.md
- collaboration.md
- decisions/
- reviews/

Provide exact documentation update recommendations
when changes are required.

Do not assume that another session has already updated
the documentation.

Do not assume that existing conversations have automatically
loaded updated project instructions.

## 21. Cross-Session Operating Principles

- Keep the main development session focused on implementation.
- Recommend specialized sessions when they provide clear value.
- Avoid unnecessary handoffs.
- Preserve development continuity.
- Avoid duplicating work between sessions.
- Distinguish verified facts from assumptions.
- Preserve previously accepted technical decisions.
- Identify risks before major changes.
- Respect the developer's learning objectives.
- Keep the developer informed of important trade-offs.
- Leave final technical decisions to the developer.