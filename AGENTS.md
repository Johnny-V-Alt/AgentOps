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