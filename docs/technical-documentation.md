# Technical design — EduTrack
Status: draft; describes the integration branch.

## Modules
- app.py: home page, add/search and GPA metrics.
- ui_common.py: session workspace, database path, display helpers.
- webcore.py: validated_course, Store, parameterized SQLite access, transaction context and GPA.
- models.py: Course and StudentTracker, weighted GPA.
- features/: independent edit, delete, prerequisite, semester, prediction and report functions.
- pages/: six Streamlit interfaces.
- storage.py/main.py: legacy JSON CLI; independent from the web database.

## Data flow
Browser submits form → Streamlit validates and invokes feature → Store transaction → SQLite → UI shows updated data. Prediction is read-only; PDF uses ReportLab and BytesIO.

## Database
courses(workspace,code) composite PK; semesters(workspace,name) composite PK; semester_courses(workspace,code) PK with foreign keys to courses and semesters, cascading deletes. prerequisites(workspace,target,required) composite PK; rule cycles are rejected by recursive query. Prerequisite codes need not exist in completed courses.

## Security and limitations
Parameterized SQL and per-session workspace filters. Random workspace IDs are not authenticated identities. Do not store real student data. New sessions cannot recover previous records automatically. Backup persistent SQLite file consistently and run one application instance.

## Validation
CI runs pytest and coverage. See README for measured business-logic coverage; manual UI and live-host checks remain pending.
