"""User-related Pydantic schemas."""
from pydantic import BaseModel, Field
from datetime import datetime


class UserBase(BaseModel):
    """Base user model."""
    id: str
    email: str
    name: str
    created_at: datetime


class UserCreate(BaseModel):
    """Schema for creating a new user."""
    email: str = Field(..., min_length=1, max_length=255)
    password: str = Field(..., min_length=8)
    name: str = Field(..., min_length=1, max_length=255)


class UserLogin(BaseModel):
    """Schema for user login."""
    email: str = Field(..., min_length=1, max_length=255)
    password: str = Field(..., min_length=8)


class UserResponse(UserBase):
    """Full user response including active status."""
    active: bool

