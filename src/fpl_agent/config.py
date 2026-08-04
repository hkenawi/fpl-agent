"""Application configuration loaded from environment variables and .env files."""

from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict
)

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    fpl_base_url: str = "https://fantasy.premierleague.com/api"

settings = Settings()