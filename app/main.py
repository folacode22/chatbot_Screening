from datetime import datetime, timezone
from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from sqlalchemy.orm import Session, selectinload
from app.config import settings
from app.database import Base, engine, get_db
from app.models import ScreeningResponse, ScreeningSession
from app.schemas import ResponseCreate, ResponseRead, ScreenResult, SessionCreate, SessionRead
from app.question_bank import QUESTIONS
from app.screening_engine import evaluate_screening

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.app_name,
    description="Academic prototype API. Not a diagnostic tool; screening rules are not clinically validated.",
    version="0.1.0",
)

# Serve the built React/Vite frontend from the same FastAPI deployment.
# Vercel includes frontend/dist in the Python function bundle (see vercel.json).
FRONTEND_DIST = Path(__file__).resolve().parent.parent / "frontend" / "dist"
app.mount(
    "/assets",
    StaticFiles(directory=str(FRONTEND_DIST / "assets"), check_dir=False),
    name="frontend-assets",
)

@app.get("/", include_in_schema=False)
def frontend_homepage():
    index_file = FRONTEND_DIST / "index.html"
    if index_file.is_file():
        return FileResponse(index_file)
    return {
        "service": "LASU Malaria and Febrile Disease Screening",
        "status": "API is running; frontend build was not found.",
        "docs": "/docs",
    }

@app.get("/health")
@app.get("/api/health")
def health():
    return {"status": "ok", "service": "lasu-screening-api"}

@app.get(f"{settings.api_prefix}/questions")
def get_questions():
    return QUESTIONS

@app.post(f"{settings.api_prefix}/sessions", response_model=SessionRead, status_code=201)
def create_session(payload: SessionCreate, db: Session = Depends(get_db)):
    if not payload.disclaimer_accepted:
        raise HTTPException(status_code=400, detail="The screening disclaimer must be accepted.")
    session = ScreeningSession(disclaimer_accepted=True)
    db.add(session)
    db.commit()
    db.refresh(session)
    return session

@app.post(f"{settings.api_prefix}/sessions/{{session_id}}/responses", response_model=ResponseRead, status_code=201)
def add_response(session_id: int, payload: ResponseCreate, db: Session = Depends(get_db)):
    session = db.get(ScreeningSession, session_id)
    if session is None:
        raise HTTPException(status_code=404, detail="Screening session not found.")
    if session.status != "in_progress":
        raise HTTPException(status_code=409, detail="This screening session is already completed.")
    known_keys = {q["key"] for q in QUESTIONS}
    if payload.question_key not in known_keys:
        raise HTTPException(status_code=400, detail="Unknown question key.")
    response = ScreeningResponse(
        session_id=session_id,
        question_key=payload.question_key,
        answer=payload.answer.strip(),
    )
    db.add(response)
    db.commit()
    db.refresh(response)
    return response

@app.post(f"{settings.api_prefix}/sessions/{{session_id}}/screen", response_model=ScreenResult)
def screen_session(session_id: int, db: Session = Depends(get_db)):
    session = db.query(ScreeningSession).options(
        selectinload(ScreeningSession.responses)
    ).filter(ScreeningSession.id == session_id).first()
    if session is None:
        raise HTTPException(status_code=404, detail="Screening session not found.")
    if session.status != "in_progress":
        raise HTTPException(status_code=409, detail="This screening session has already been completed.")

    responses = {item.question_key: item.answer for item in session.responses}
    result = evaluate_screening(responses)
    session.status = "completed"
    session.completed_at = datetime.now(timezone.utc)
    session.outcome = result["outcome"]
    session.warning_detected = result["warning_detected"]
    db.commit()
    return ScreenResult(session_id=session_id, status="completed", **result)

@app.get(f"{settings.api_prefix}/sessions/{{session_id}}")
def get_session(session_id: int, db: Session = Depends(get_db)):
    session = db.query(ScreeningSession).options(
        selectinload(ScreeningSession.responses)
    ).filter(ScreeningSession.id == session_id).first()
    if session is None:
        raise HTTPException(status_code=404, detail="Screening session not found.")
    return {
        "id": session.id,
        "created_at": session.created_at,
        "status": session.status,
        "outcome": session.outcome,
        "warning_detected": session.warning_detected,
        "responses": [
            {"question_key": r.question_key, "answer": r.answer}
            for r in session.responses
        ],
    }
