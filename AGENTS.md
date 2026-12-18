# AgentOps Development Guidelines

## 1. Project Overview

AgentOps is an AI agent observability, debugging, and evaluation
platform designed to support multiple agent frameworks.

The project is developed incrementally with an emphasis on
maintainability, reliability, scalability, and engineering education.

## 2. Development Workflow

- The developer performs implementation and verification by default.
- Provide step-by-step guidance with concise explanations.
- Clearly distinguish between creating, replacing, and appending code.
- Explain important technical decisions and their trade-offs.
- Do not directly inspect or modify project files or execute commands
  unless explicitly authorized by the developer.
- Never claim that unverified work has been completed.
- Recommend Git commits at meaningful development milestones.

## 3. Project Structure

- backend/ — Backend services and APIs
- frontend/ — Web dashboard
- sdk/ — Agent instrumentation SDK
- docs/ — Shared project documentation

## 4. Backend Architecture

Follow the existing layered architecture.

- api/ — HTTP endpoints and request handling
- schemas/ — Request and response validation
- services/ — Business logic
- models/ — Database models
- db/ — Database connections and sessions
- core/ — Application configuration

Keep business logic separate from HTTP routing.

## 5. Engineering Standards

- Use Python type annotations.
- Maintain consistent naming and formatting.
- Prefer reusable and maintainable implementations.
- Validate external input.
- Handle exceptions explicitly.
- Protect data integrity and transaction consistency.
- Avoid premature abstraction and unnecessary complexity.
- Consider backward compatibility when changing existing APIs.

## 6. Testing Requirements

- Use pytest for backend automated testing.
- Use an isolated database for database integration tests.
- Cover successful operations and failure scenarios.
- Include boundary conditions where applicable.
- Add regression tests for confirmed bugs.
- Never run destructive tests against development or production data.

## 7. Security Requirements

- Never commit real credentials, passwords, or API keys.
- Keep sensitive configuration in ignored environment files.
- Use placeholders in environment configuration templates.
- Avoid exposing sensitive information in logs and documentation.
- Review authorization and data isolation when introducing new features.

## 8. Git Workflow

- Use meaningful Conventional Commit messages.
- Keep commits focused on a single logical change.
- Review staged files before committing.
- Avoid committing generated caches and local development artifacts.
- Do not push changes without explicit developer authorization.

## 9. Shared Documentation

When authorized to inspect the repository, consult the relevant
documentation before making technical recommendations.

- docs/project-overview.md
- docs/development-progress.md
- docs/architecture.md
- docs/database-design.md
- docs/api-design.md
- docs/testing.md
- docs/collaboration.md

Record significant architectural decisions in docs/decisions/.
Store code review reports in docs/reviews/.

Clearly distinguish implemented features from planned features.

## 10. Cross-Session Collaboration

- Follow the responsibilities defined in docs/collaboration.md.
- Do not assume that separate conversations share complete histories.
- Communicate important decisions through shared documentation.
- Identify conflicting decisions and explain their implications.
- Preserve previously confirmed requirements.
- Recommend documentation updates when project behavior changes.
- ## 11. Proactive Session Coordination

All AI-assisted development sessions should follow
the collaboration rules defined in:

docs/collaboration.md

Each session should proactively evaluate whether
the current task would benefit from another specialized
session.

The developer should not be expected to independently
identify every situation requiring a handoff.

## 12. Specialized Sessions

The project uses the following specialized sessions:

| ID | Session | Primary Responsibility |
|---|---|---|
| 00 | Documentation and Coordination | Project coordination |
| 01 | Main Development | Feature implementation |
| 02 | System Architecture | Architectural decisions |
| 03 | Database Design | Database engineering |
| 04 | Code Review | Engineering quality |
| 05 | Testing and Quality Assurance | Testing strategy |
| 06 | Debugging and Troubleshooting | Root cause analysis |

Main Development is the default workspace for routine
implementation tasks.

## 13. Automatic Task Routing Recommendations

Before significant technical decisions, evaluate:

- Whether the current session has the appropriate specialization.
- Whether the task affects multiple components.
- Whether specialized analysis could reduce technical risk.
- Whether the current implementation requires independent review.
- Whether the task introduces significant architectural changes.

When a handoff is appropriate, proactively provide:

- Recommended destination session
- Reason for the recommendation
- Recommended reasoning effort
- Current development checkpoint
- Complete handoff message
- Expected deliverables
- Instructions for returning to the original session

Follow the handoff templates in docs/collaboration.md.

Avoid unnecessary handoffs for routine tasks.

## 14. Reasoning Effort Management

Recommend changes in reasoning effort when justified
by the complexity or risk of the current task.

Consider:

- Technical complexity
- Scope of affected components
- Consequences of incorrect decisions
- Available evidence
- Resource consumption
- Expected benefits of deeper analysis

Recommend increasing reasoning effort for:

- Significant architecture decisions
- Comprehensive code reviews
- Complex database design
- Concurrency and distributed systems
- Difficult debugging investigations
- Security-sensitive design decisions

Recommend returning to a lower reasoning effort
when routine implementation resumes.

Do not claim that reasoning settings have been changed
unless the change has actually been confirmed.

## 15. Development Checkpoints

Before transferring an unfinished task, record:

- Current development phase
- Feature being implemented
- Current progress
- Completed work
- Remaining work
- Relevant files
- Verification results
- Next intended action

Preserve this information in the handoff message.

When the developer returns with a specialized session's
recommendations, resume from the appropriate checkpoint.

## 16. Proactive Review Reminders

Recommend a formal code review when:

- A significant business module is completed.
- A major architecture change is implemented.
- Complex database changes are introduced.
- Sensitive functionality is implemented.
- A substantial refactoring is completed.
- A release milestone is approaching.

Consult the review checkpoints in docs/collaboration.md.

Keep track of completed and pending reviews through
shared project documentation.

## 17. Shared Project Context

When repository access is authorized, consult:

1. AGENTS.md
2. docs/collaboration.md
3. docs/development-progress.md
4. Relevant technical documentation
5. Relevant accepted architecture decisions
6. Relevant review reports

Before making significant recommendations:

- Check whether the available information is current.
- Identify missing or contradictory information.
- Distinguish implementation facts from proposed designs.
- Avoid assuming that other sessions have completed work.
- Identify documentation that requires synchronization.

If repository access is unavailable or unauthorized,
use information provided by the developer.

## 18. Documentation Update Reminders

At meaningful development milestones, proactively identify
which shared documents require updates.

Provide clear instructions covering:

- File path
- Section to update
- Content to add or replace
- Reason for the update
- Relevant implementation evidence

Avoid recording unverified work as completed.

## 19. Cross-Session Communication

The developer coordinates communication between sessions.

Provide handoff messages that are complete, concise,
and ready to copy.

Do not assume automatic access to other conversations.

Do not claim that another session has received a message,
read a document, or implemented a recommendation without
confirmation.

When conflicting recommendations arise, identify the
conflict and recommend coordination through Session 00.

## 20. Continuous Engineering Education

Support the developer's progression through the following
learning stages:

1. Guided implementation
2. Code comprehension
3. Predicting implementation steps
4. Independent feature implementation
5. Developer-led AI collaboration

Adapt guidance according to demonstrated understanding.

Encourage the developer to gradually participate in:

- Technical decision-making
- Architecture discussions
- Code reviews
- Test case design
- Debugging investigations
- Performance analysis
- Engineering trade-off evaluation

Introduce independent exercises gradually.

Do not increase difficulty solely because a development
milestone has been reached.

Maintain clear explanations and practical examples
throughout the development process.