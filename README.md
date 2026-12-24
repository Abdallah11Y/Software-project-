# EduTrack — Academic Resource Planner

A Python and Streamlit demonstration for managing course grades, academic planning and GPA.

## Run locally
Use Python 3.12.
```bash
python -m venv .venv
# Activate: source .venv/bin/activate (macOS/Linux)
# Activate: .venv\Scripts\Activate.ps1 (Windows PowerShell)
python -m pip install -r requirements-dev.txt
python -m streamlit run app.py
```
Open http://localhost:8501. The original CLI remains available with `python main.py`.

## Features
- Add and search courses and calculate weighted cumulative GPA.
- Edit and delete courses (PRs #28, #29).
- Configure prerequisites and plan semesters (PRs #30, #31).
- Predict GPA and download PDF reports (PRs #32, #33).

## Architecture
Streamlit pages call feature modules and the SQLite Store in webcore.py. models.py contains Course and StudentTracker. The legacy CLI uses JSON separately.

## Testing
```bash
python -m pytest testcore.py tests -v --cov=models --cov=webcore --cov=features --cov-report=term-missing
```
CI run [51588339307](https://github.com/Abdallah11Y/Software-project-/actions/runs/51588339307) reported 35 passing tests, including seven UI smoke tests, and 99% coverage of selected business modules. [Container delivery run](https://github.com/Abdallah11Y/Software-project-/actions/runs/51589914235) successfully published the tested image. The team has supplied a public demo URL; independent live verification remains pending.

## Data and deployment
Set EDUTRACK_DB to a writable persistent SQLite path. Demo workspaces use random session IDs, not authentication; refreshing or reconnecting may create a new workspace. Use fictional records only. Public demo (team-provided URL): [EduTrack live app](https://edutrack-academic-planner.streamlit.app/). Independent live verification and hosted SQLite durability remain pending. See [deployment guide](docs/deployment.md).

## Team and evidence
Assigned feature owners: Abdullah (edit/delete), Moh (prerequisites/semesters), Omar (prediction/PDF). See linked PRs for actual contributions. Integration and documentation assistance was generated with ChatGPT; team members must review and validate it.

See [SRS](docs/SRS.md), [technical documentation](docs/technical-documentation.md), [diagrams](docs/diagrams/system-models.md) and [Agile records](docs/agile/).

## Docker local demo
Run `docker compose up --build -d` and open http://localhost:8501. The named volume preserves SQLite files across container replacement. Do not use `docker compose down -v` unless intentionally deleting demo data.
