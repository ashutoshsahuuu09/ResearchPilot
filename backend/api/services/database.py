"""
Database Service
MongoDB connection and operations management.
"""
from pymongo import MongoClient, ASCENDING
from pymongo.errors import ConnectionFailure, DuplicateKeyError
from typing import Any, Optional, Dict
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class Database:
    """Singleton database manager."""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        
        try:
            from ..config import settings
            self.client = MongoClient(settings.MONGODB_URI, serverSelectionTimeoutMS=5000)
            self.db = self.client[settings.DATABASE_NAME]
            self._initialized = True
        except Exception as e:
            logger.error(f"Database connection error: {e}")
            raise
    
    @property
    def users(self) -> Any:
        return self.db["users"]
    
    @property
    def research_projects(self) -> Any:
        return self.db["research_projects"]
    
    @property
    def research_documents(self) -> Any:
        return self.db["research_documents"]
    
    @property
    def academic_papers(self) -> Any:
        return self.db["academic_papers"]
    
    @property
    def saved_papers(self) -> Any:
        return self.db["saved_papers"]
    
    @property
    def conversations(self) -> Any:
        return self.db["conversations"]
    
    @property
    def messages(self) -> Any:
        return self.db["messages"]
    
    @property
    def research_notes(self) -> Any:
        return self.db["research_notes"]
    
    @property
    def literature_reviews(self) -> Any:
        return self.db["literature_reviews"]
    
    @property
    def generated_reports(self) -> Any:
        return self.db["generated_reports"]
    
    @property
    def citations(self) -> Any:
        return self.db["citations"]
    
    @property
    def usage_logs(self) -> Any:
        return self.db["usage_logs"]


def get_db() -> Database:
    """Get or create the database instance."""
    return Database()


def close_db():
    """Close database connection."""
    db = Database._instance
    if db and hasattr(db, 'client'):
        db.client.close()
