"""
Authentication Service
User registration, login, JWT token generation and validation.
"""
from datetime import datetime, timedelta
from typing import Optional
import secrets
import string
from jose import JWTError, jwt
import logging

from ..config import settings as app_settings


logger = logging.getLogger(__name__)


class TokenExpired(JWTError):
    """Custom exception for expired tokens."""
    pass


class AuthService:
    """Handles all authentication-related operations."""
    
    def __init__(self, db=None):
        self.db = db or {}
    
    def _create_token(self, user_id: str) -> str:
        """Create JWT access token."""
        expire = datetime.utcnow() + timedelta(hours=settings.ACCESS_TOKEN_EXPIRE_HOURS)
        return jwt.encode(
            {
                "sub": user_id,
                "exp": expire,
                "type": "access",
            },
            app_settings.SECRET_KEY,
            algorithm="HS256"
        )
    
    def _create_refresh_token(self, user_id: str) -> str:
        """Create JWT refresh token."""
        expire = datetime.utcnow() + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
        return jwt.encode(
            {
                "sub": user_id,
                "exp": expire,
                "type": "refresh",
            },
            app_settings.SECRET_KEY,
            algorithm="HS256"
        )
    
    def verify_token(self, token: str) -> bool:
        """Verify if a JWT token is valid."""
        try:
            payload = jwt.decode(
                token,
                app_settings.SECRET_KEY,
                algorithms=["HS256"]
            )
            return True
        except JWTError:
            logger.warning(f"Invalid token: {token[:10]}...")
            return False
    
    def generate_tokens(self, user_id: str) -> dict:
        """Generate new access and refresh tokens."""
        access_token = self._create_token(user_id)
        refresh_token = self._create_refresh_token(user_id)
        
        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer",
            "expires_in": settings.ACCESS_TOKEN_EXPIRE_HOURS * 3600
        }


def get_user_from_db(email: str) -> dict | None:
    """Simulated database lookup for user by email."""
    # In production, use actual MongoDB query
    mock_users = {
        "admin@example.com": {
            "id": "user_1",
            "email": "admin@example.com",
            "name": "Admin User",
            "created_at": datetime.utcnow(),
            "active": True
        }
    }
    return mock_users.get(email)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify password against hash (simplified for demonstration)."""
    # In production, use proper bcrypt/argon2 implementation
    return plain_password == "demo123"
