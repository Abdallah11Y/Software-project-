# Release validation
Verified baseline: main commit fc29b9c9f4749c724cedeabe806cb6aafa75671d; CI run [51587064727](https://github.com/Abdallah11Y/Software-project-/actions/runs/51587064727): 28 passed, 99% selected business-module coverage. Integration PR #34 merged after Omar's approval.

This follow-up adds UI smoke tests and a tested container publishing workflow. Container publishing is continuous delivery, not deployment to a live server. Verify its first run after merging.

## Manual acceptance (record actual results)
- Add CS101 (3 credits, A) and MATH101 (3 credits, B): GPA 3.50.
- Edit MATH101 to A: GPA 4.00.
- Define CS101 as prerequisite of CS201: eligible.
- Create Fall and assign both courses: GPA 4.00, 6 credits.
- Predict a 3-credit B: GPA 3.67; existing GPA unchanged.
- Download PDF and inspect GPA, records and semester.
- Confirm deletion of MATH101: one course remains.
- Verify an independent browser session cannot view these records.
- Verify hosted URL and persistent disk configuration; session identity is not durable.

Record actual tester, date, result and evidence for each scenario. Do not represent this checklist as completed manual testing.

## Release blockers
Actual Scrum notes, repository milestone links and branch protection verification, team acceptance, public HTTPS host and deployment credentials. No public URL is claimed.
