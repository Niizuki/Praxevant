from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="FERNHILL_", env_file=".env")

    database_url: str = "sqlite:///./fernhill.db"
    environment: str = "development"
    secret_key: str = "dev-secret-change-me"
    sendgrid_api_key: str = ""
    notify_from: str = "bookings@fernhill.example"
    # TODO: remove once everyone is on the 2025 prices
    legacy_pricing: bool = True


settings = Settings()
