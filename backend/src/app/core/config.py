from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "OLI Backend"
    app_version: str = "0.1.0"
    environment: str = "local"
    api_v1_prefix: str = "/api/v1"
    database_url: str = "postgresql+psycopg://oli:oli@localhost:5432/oli"
    backend_cors_origins: list[str] = ["http://localhost:5173"]
    cors_allow_methods: list[str] = ["GET", "POST", "PATCH", "OPTIONS"]
    cors_allow_headers: list[str] = ["Content-Type", "X-Session-Id"]
    cors_max_age: int = 600
    rate_limit_login: str = "10/minute"
    rate_limit_register: str = "10/minute"
    session_ttl_minutes: int = 60 * 24
    db_pool_recycle_seconds: int = 3600

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


settings = Settings()
