# Code Review Report — XXXX

## 1. Review Information

| Field | Value |
|---|---|
| Review ID | CR-XXXX |
| Review Date | YYYY-MM-DD |
| Reviewer | TBD |
| Review Type | TBD |
| Branch | TBD |
| Commit Hash | TBD |
| Review Status | In Progress |

## 2. Review Objectives

Describe the purpose of this review.

- Identify potential defects.
- Evaluate code quality.
- Verify architectural consistency.
- Identify security risks.
- Evaluate maintainability.
- Assess test coverage.
- Identify performance concerns.

## 3. Review Scope

### Included Components

- TBD

### Excluded Components

- TBD

### Reviewed Files

| File | Purpose |
|---|---|
| TBD | TBD |

### Review Limitations

Document unavailable information, unexecuted tests,
environment limitations, and unverified assumptions.

## 4. Executive Summary

Provide a concise assessment of the reviewed implementation.

### Overall Assessment

TBD

### Key Findings

- TBD

### Recommended Actions

- TBD

## 5. Severity Classification

| Priority | Severity | Definition |
|---|---|---|
| P0 | Critical | Immediate action required |
| P1 | High | Significant correctness or security risk |
| P2 | Medium | Important improvement or moderate defect |
| P3 | Low | Minor issue or optional improvement |

Severity should reflect actual impact, likelihood,
affected users, and available mitigations.

## 6. Findings Summary

| Priority | Total | Open | Fixed | Verified |
|---|---:|---:|---:|---:|
| P0 | TBD | TBD | TBD | TBD |
| P1 | TBD | TBD | TBD | TBD |
| P2 | TBD | TBD | TBD | TBD |
| P3 | TBD | TBD | TBD | TBD |

## 7. Detailed Findings

### CR-XXXX-001 — Finding Title

| Field | Value |
|---|---|
| Priority | TBD |
| Category | TBD |
| Status | Open |
| Affected File | TBD |
| Affected Lines | TBD |
| Confidence | TBD |

#### Description

Describe the identified problem.

#### Evidence

Provide relevant code, test results, or reproducible
observations.

Remove sensitive information from all examples.

#### Root Cause

Explain why the issue occurs.

Clearly label hypotheses that require further investigation.

#### Impact

Describe the potential consequences.

#### Reproduction Steps

1. TBD
2. TBD
3. TBD

#### Recommended Solution

Describe the proposed correction and relevant trade-offs.

#### Verification Method

Describe how the correction should be tested.

#### Resolution

Record the implemented solution and associated commit.

#### Re-review Result

Record whether the fix has been independently verified.

---

## 8. Architecture Review

- [ ] Module responsibilities are clearly defined.
- [ ] Dependency direction is appropriate.
- [ ] Application layers are properly separated.
- [ ] Circular dependencies are avoided.
- [ ] Architectural decisions are documented.
- [ ] Unnecessary complexity is avoided.
- [ ] Extension points are appropriate.

## 9. Code Quality Review

- [ ] Naming conventions are consistent.
- [ ] Functions have clear responsibilities.
- [ ] Type annotations are appropriate.
- [ ] Duplicate logic is minimized.
- [ ] Error handling is consistent.
- [ ] Unused imports are removed.
- [ ] Dead code is identified.
- [ ] Code formatting is consistent.
- [ ] Comments explain important decisions.

## 10. Database Review

- [ ] Data types are appropriate.
- [ ] Primary keys are correctly defined.
- [ ] Foreign key constraints are appropriate.
- [ ] Indexes match expected query patterns.
- [ ] Transactions have clear boundaries.
- [ ] Failed operations are rolled back.
- [ ] Concurrent updates are handled safely.
- [ ] Database session resources are released.
- [ ] Migrations have been reviewed.
- [ ] Data retention requirements are considered.

## 11. API Review

- [ ] HTTP methods are appropriate.
- [ ] URL naming is consistent.
- [ ] Request validation is complete.
- [ ] Response schemas are defined.
- [ ] HTTP status codes are appropriate.
- [ ] Error messages are consistent.
- [ ] Pagination is bounded.
- [ ] Resource ownership is validated.
- [ ] API documentation is accurate.
- [ ] Backward compatibility is considered.

## 12. Security Review

- [ ] Credentials are excluded from version control.
- [ ] Sensitive configuration is protected.
- [ ] Authentication requirements are identified.
- [ ] Authorization requirements are identified.
- [ ] Cross-project access restrictions are evaluated.
- [ ] Sensitive information is excluded from logs.
- [ ] Input validation is appropriate.
- [ ] Database queries use safe parameter handling.
- [ ] Production debug settings are reviewed.
- [ ] Dependency security is evaluated.
- [ ] Execution data privacy is considered.

## 13. Performance Review

- [ ] Unnecessary database queries are identified.
- [ ] N+1 query patterns are evaluated.
- [ ] Large result sets are bounded.
- [ ] Blocking operations are identified.
- [ ] Connection pool configuration is reviewed.
- [ ] Memory usage is considered.
- [ ] Background processing opportunities are evaluated.
- [ ] Performance claims are supported by measurements.

## 14. Testing Review

- [ ] Successful scenarios are covered.
- [ ] Failure scenarios are covered.
- [ ] Boundary conditions are covered.
- [ ] Database isolation is verified.
- [ ] Tests are independent of execution order.
- [ ] Regression tests cover confirmed defects.
- [ ] Concurrent operations are tested where necessary.
- [ ] Test assertions verify meaningful behavior.
- [ ] Test coverage gaps are documented.

## 15. Documentation Review

- [ ] README reflects the current project.
- [ ] Architecture documentation is accurate.
- [ ] Database documentation matches the schema.
- [ ] API documentation matches implementation.
- [ ] Testing instructions are reproducible.
- [ ] Development progress is up to date.
- [ ] Significant decisions are documented.

## 16. Automated Analysis Results

| Tool | Purpose | Result |
|---|---|---|
| Ruff | Static code analysis | Not run |
| Ruff Format | Formatting verification | Not run |
| Type checker | Type checking | Not run |
| pytest | Automated testing | Not run |
| pytest-cov | Coverage analysis | Not run |
| Dependency audit | Dependency security | Not run |

Record the actual commands and relevant tool versions.

Do not report unexecuted checks as successful.

## 17. Technical Debt

| ID | Description | Impact | Priority |
|---|---|---|---|
| TD-001 | TBD | TBD | TBD |

Document known limitations and deferred improvements.

## 18. Remediation Plan

| Finding ID | Action | Priority | Owner | Status |
|---|---|---|---|---|
| CR-XXXX-001 | TBD | TBD | TBD | Open |

Available statuses:

- Open
- In Progress
- Fixed
- Verified
- Deferred
- Accepted Risk
- Closed

Deferred findings and accepted risks should include
a documented justification.

## 19. Re-review

| Finding ID | Fix Commit | Verification | Result |
|---|---|---|---|
| CR-XXXX-001 | TBD | TBD | TBD |

Verify that fixes address the original issue and
do not introduce regressions.

## 20. Final Assessment

### Review Outcome

Select one outcome:

- Approved
- Approved with Recommendations
- Changes Requested
- Blocked
- Inconclusive

### Remaining Risks

- TBD

### Release Readiness

TBD

### Next Review Trigger

TBD

## 21. Lessons Learned

Record engineering knowledge gained during this review.

- Problems discovered
- Root causes
- Diagnostic techniques
- Design improvements
- Prevention strategies

## 22. Related Documents

- ../project-overview.md
- ../architecture.md
- ../database-design.md
- ../api-design.md
- ../testing.md
- ../collaboration.md
- ../decisions/