from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "LASU Malaria and Febrile Disease Screening API"
    database_url: str = "sqlite:///./lasu_screening.db"
    api_prefix: str = "/api/v1"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
