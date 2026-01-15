import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    """Application configuration settings"""
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL", 
        "postgresql://postgres:root@localhost:5432/task_db"
    )
    SQLALCHEMY_ECHO: bool = True
    APP_NAME: str = "Task Management System"
    APP_VERSION: str = "1.0.0"

settings = Settings()