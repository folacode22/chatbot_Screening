from datetime import datetime, timezone
from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base

def utc_now():
    return datetime.now(timezone.utc)

class ScreeningSession(Base):
    __tablename__ = "screening_sessions"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    status: Mapped[str] = mapped_column(String(30), default="in_progress")
    outcome: Mapped[str | None] = mapped_column(String(40), nullable=True)
    warning_detected: Mapped[bool] = mapped_column(Boolean, default=False)
    disclaimer_accepted: Mapped[bool] = mapped_column(Boolean, default=False)
    responses: Mapped[list["ScreeningResponse"]] = relationship(
        back_populates="session", cascade="all, delete-orphan"
    )

class ScreeningResponse(Base):
    __tablename__ = "screening_responses"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    session_id: Mapped[int] = mapped_column(ForeignKey("screening_sessions.id"), index=True)
    question_key: Mapped[str] = mapped_column(String(80))
    answer: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now)
    session: Mapped[ScreeningSession] = relationship(back_populates="responses")
