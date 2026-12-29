"""
Database and Configuration Settings
MongoDB connection string, session management, and constants.
"""
from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    """Application configuration settings."""
    
    # MongoDB Configuration
    MONGODB_URI: str = "mongodb://localhost:27017/researchpilot"
    DATABASE_NAME: str = "researchpilot"
    USE_SSL: bool = True
    
    # Secret Key for JWT
    SECRET_KEY: str = "your-secret-key-change-in-production-12345678"
    
    # Token expiration (hours)
    ACCESS_TOKEN_EXPIRE_HOURS: int = 24
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    # AI Provider Configuration
    OLLAMA_HOST: str = "http://localhost:11434"
    DEFAULT_MODEL: str = "qwen2.5:7b"
    
    # File Upload Limits
    MAX_FILE_SIZE: int = 50 * 1024 * 1024  # 50 MB
    ALLOWED_EXTENSIONS: set = {"pdf", "docx", "txt"}
    
    @property
    def is_development(self) -> bool:
        return os.getenv("ENVIRONMENT") == "development" or True


settings = Settings()
