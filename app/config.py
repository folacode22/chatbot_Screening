import os
from pydantic_settings import BaseSettings, SettingsConfigDict

_default_database_url = (
    "sqlite:////tmp/lasu_screening.db"
    if os.getenv("VERCEL")
    else "sqlite:///./lasu_screening.db"
)

class Settings(BaseSettings):
    app_name: str = "LASU Malaria and Febrile Disease Screening API"
    database_url: str = _default_database_url
    api_prefix: str = "/api/v1"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
