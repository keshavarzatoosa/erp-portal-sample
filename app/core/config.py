from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str
    APP_VERSION: str

    HOST: str
    PORT: int

    DEBUG: bool
    ODOO_USERNAME: str
    ODOO_PASSWORD: str
    ODOO_DB: str
    ODOO_HOST: str
    ODOO_PORT: int
    ODOO_URL: str

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()