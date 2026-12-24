# Deployment guide
Status: proposed; no live URL or cloud credentials verified.

Use a single persistent Linux host/container, such as an Azure student subscription with a mounted writable volume. Set EDUTRACK_DB=/data/edutrack.sqlite3 and launch:
```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py --server.address=0.0.0.0 --server.port=8501
```
Expose via HTTPS reverse proxy or managed ingress. Mount /data persistently. Restrict access as appropriate and use fictional demo data. Verify health endpoint /_stcore/health, all six pages, persistence across app restart using the same workspace where possible, and document session identity limitations. Configure hosting credentials via GitHub environment secrets or OIDC; never commit them. CI is already defined; automated release to a real host requires provisioning and configuration. Add verified URL to README only after deployment.

## Container deployment readiness
The tested container publishing workflow has succeeded: https://github.com/Abdallah11Y/Software-project-/actions/runs/51589914235. The repository also includes compose.yaml: run `docker compose up --build -d` on a Docker host. It binds port 8501 to loopback and mounts a named persistent volume. For public hosting configure an HTTPS reverse proxy, backup, and suitable access controls. No hosting account is currently connected; a deployment URL and end-to-end live verification are still required.
