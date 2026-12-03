from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


PROJECT_ROOT = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    gemini_api_key: str

    model_config = SettingsConfigDict(
        extra='ignore',
        env_file=PROJECT_ROOT / '.env',
    )

settings = Settings()
