# LASU Malaria & Febrile Disease Screening Prototype v0.2

Combined React/Vite frontend and FastAPI/SQLite backend starter.

## Windows setup (PowerShell)

From the extracted project root, Terminal 1 (backend):

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Terminal 2 (frontend):

```powershell
cd frontend
Copy-Item .env.example .env
npm install
npm run dev
```

Open the Vite URL printed by npm (normally http://127.0.0.1:5173).

## Safety and limitations
Academic prototype only; not a diagnostic tool. No clinically validated screening thresholds or warning-sign rules are configured. It does not diagnose or recommend medication. The frontend collects and submits responses and displays the backend's placeholder output. Seek professional assessment and testing. Emergency signs require urgent care.

Authentication, clinical validation, privacy/security review, production deployment, and browser end-to-end testing remain outstanding.


## Vercel deployment

This repository includes a Vercel configuration:
- `frontend/` is built with Vite and published from `frontend/dist`.
- `api/index.py` exposes the FastAPI application as a Vercel Python Function.
- Requests beginning with `/api/` are routed to FastAPI.
- The frontend uses same-origin `/api/v1` requests by default. No `VITE_API_URL` is needed for a single-domain Vercel deployment.

In Vercel, import the repository and keep the **Root Directory** set to the repository root (the folder containing `vercel.json`, `package.json`, `app/`, and `frontend/`). Use the detected/default build settings or:
- Build command: `npm run build`
- Output directory: `frontend/dist`

### Database note
When no `DATABASE_URL` is configured on Vercel, this prototype uses `/tmp/lasu_screening.db` so the function can initialize. Vercel's `/tmp` storage is temporary and is not a reliable persistent database. For persistent screening sessions, configure `DATABASE_URL` to a managed PostgreSQL database before real use. Do not use this prototype for clinical decisions; the screening rules remain unvalidated.
