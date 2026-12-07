from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: str = "development"
    database_url: str
    supabase_url: str
    supabase_service_role_key: str
    supabase_storage_bucket: str = "image-assets"
    jwt_secret: str
    access_token_expire_minutes: int = 15
    refresh_token_expire_days: int = 30
    auth_cookie_name: str = "refresh_token"
    auth_cookie_secure: bool = False
    auth_cookie_samesite: Literal["lax", "strict", "none"] = "lax"

    @property
    def refresh_token_max_age_seconds(self) -> int:
        return self.refresh_token_expire_days * 24 * 60 * 60

    model_config = SettingsConfigDict(
        env_file=Path(__file__).resolve().parents[2] / ".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]  # Values are loaded from the environment.
