from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field

class SessionCreate(BaseModel):
    disclaimer_accepted: bool

class SessionRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime
    status: str
    outcome: str | None
    warning_detected: bool

class ResponseCreate(BaseModel):
    question_key: str = Field(min_length=1, max_length=80)
    answer: str = Field(min_length=1, max_length=500)

class ResponseRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    question_key: str
    answer: str
    created_at: datetime

class ScreenResult(BaseModel):
    session_id: int
    status: str
    outcome: str
    warning_detected: bool
    message: str
    clinical_validation_status: str
