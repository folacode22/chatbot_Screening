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

This project is deployed as one FastAPI application that also serves the built React/Vite frontend:
- Vercel runs `npm run build` to create `frontend/dist`.
- `api/index.py` exposes the FastAPI application.
- `app/main.py` serves `frontend/dist/index.html` at `/` and static assets at `/assets/*`.
- The API remains available under `/api/v1/*`; `/docs` exposes the API documentation.
- `vercel.json` includes the built frontend files in the Python function bundle.

In Vercel, set the project Root Directory to the repository root (the folder containing `vercel.json`, `package.json`, `app/`, `api/`, and `frontend/`). Remove any dashboard overrides for Build Command, Output Directory, or Install Command if they conflict with the repository configuration. The Build Command is `npm run build`.

After deployment, test `/`, `/docs`, `/health`, and `/api/v1/questions`.

### Database note
When no `DATABASE_URL` is configured on Vercel, this prototype uses `/tmp/lasu_screening.db`. Vercel temporary storage is not persistent. Configure a managed PostgreSQL database before relying on saved screening sessions. This is an academic prototype, not a diagnostic tool; screening rules remain unvalidated.
