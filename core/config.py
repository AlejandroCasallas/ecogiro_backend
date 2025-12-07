# core/config.py
# -*- coding: utf-8 -*-
from functools import lru_cache
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # MySQL
    MYSQL_HOST: str
    MYSQL_PORT: int = 3306
    MYSQL_DB: str
    MYSQL_USER: str
    MYSQL_PASSWORD: str

    # IA imágenes
    IA_IMAGE_ENDPOINT: str

    # Storage local
    STORAGE_DIR: str = "./storage"

    # Telegram
    TELEGRAM_BOT_TOKEN: str

    class Config:
        env_file = ".env"
        extra = "ignore"


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
