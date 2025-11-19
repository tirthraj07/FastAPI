from pydantic import BaseModel
from pydantic_settings import BaseSettings

class AppConfig(BaseSettings):
    app_name: str = "FastAPI Tutorial"
    app_version: str = "0.1.0"
    app_description: str = "FastAPI Tutorial - Tirthraj Mahajan"
    app_author: str = "Tirthraj Mahajan"
    DATABASE_URL: str

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

app_config = AppConfig()