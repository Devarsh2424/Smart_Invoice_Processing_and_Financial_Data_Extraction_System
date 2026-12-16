from pydantic_settings import BaseSettings, SettingsConfigDict
from dotenv import load_dotenv
import os

load_dotenv()

class Settings(BaseSettings):
    APP_NAME: str = "Smart Invoice Processing System"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    DATABASE_URL: str
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL")
    MAX_UPLOAD_SIZE_MB: int = 10
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
