# Software Requirements Specification — EduTrack Phase 2
Status: draft for team validation.

## Scope
Single-user-per-session academic planning demonstration; no authenticated student accounts, institutional integration or official transcript generation.

## Functional requirements and traceability
| ID | Requirement | Acceptance / evidence |
|---|---|---|
| FR01 | Add/search courses and calculate credit-weighted GPA | tests/test_foundation.py |
| FR02 | Edit name, hours and grade for existing code | #9, tests/test_edit_course.py |
| FR03 | Confirm deletion in UI and remove course | #14, tests/test_delete_course.py; manual confirmation check |
| FR04 | Define distinct, acyclic prerequisite rules; report missing/failed/passed | #3, tests/test_prerequisites.py |
| FR05 | Create semesters, assign or move courses and calculate credits/GPA | #15, tests/test_semesters.py |
| FR06 | Predict GPA with hypothetical grades without saving | #16, tests/test_prediction.py |
| FR07 | Export PDF with GPA, credits, courses and semester | #2, tests/test_reports.py |

## Nonfunctional requirements
- Validate required fields, grade and integer credits 1–30.
- Isolate workspace records; parameterize SQL; keep secrets outside source.
- Persist data in SQLite on a writable persistent volume; session identity is not durable authentication.
- Provide clear errors and accessible browser navigation; manual usability verification pending.
- Run automated tests on PRs and main; release only after review.
- Public HTTPS demo and automated deployment are release goals, not verified accomplishments.

## Constraints
Grade scale follows models.py (A/A+ = 4, F = 0); prerequisite policy D or higher is a demonstration assumption, subject to university confirmation. SQLite deployment uses one instance to avoid multi-instance file conflicts.

## Acceptance
All traceable tests pass, manual UI scenarios verified, reviewers approve, and a public deployment is tested. Actual meeting records and sign-off must be supplied by team members.
