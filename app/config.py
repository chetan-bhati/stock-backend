import os
from pydantic import field_validator
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./sqlite.db"
    PROJECT_NAME: str = "Inventory & Order Management System"
    ALLOWED_ORIGINS: str = "*"

    @field_validator("DATABASE_URL", mode="before")
    @classmethod
    def prevent_empty_string(cls, v: str) -> str:
        if not v or not v.strip():
            return "sqlite:///./sqlite.db"
        return v

    class Config:
        env_file = ".env"

settings = Settings()
