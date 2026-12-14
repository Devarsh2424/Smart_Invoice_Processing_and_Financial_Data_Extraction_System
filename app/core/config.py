from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str = "Smart Invoice Processing System"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    DATABASE_URL: str
    OPENAI_API_KEY: str = ""
    OPENAI_MODEL: str = "gpt-4.1-mini"
    MAX_UPLOAD_SIZE_MB: int = 10
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
