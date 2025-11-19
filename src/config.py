from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore", env_file_encoding="utf-8")

    # Database configuration
    database_url: str

    # Environment configuration
    environment: str = "production"

    # JWT Security configuration
    jwt_secret_key: str
    jwt_algorithm: str = "HS256"
    jwt_access_token_expire_minutes: int = 30

    # CORS configuration
    cors_origins: list[str] = ["*"]

    # API configuration
    api_title: str = "Transactions API"
    api_version: str = "1.0.0"


settings = Settings()
