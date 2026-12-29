"""Project-related Pydantic schemas."""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class Project(BaseModel):
    """Schema for a research project."""
    id: str
    title: str = Field(..., min_length=1, max_length=500)
    description: Optional[str] = None
    status: str = Field(default="active", choices=["active", "paused", "completed"])
    created_at: datetime
    updated_at: Optional[datetime] = None


class ProjectCreate(BaseModel):
    """Schema for creating a project."""
    title: str = Field(..., min_length=1, max_length=500)
    description: Optional[str] = None


class ProjectUpdate(BaseModel):
    """Schema for updating a project."""
    title: Optional[str] = Field(None, min_length=1, max_length=500)
    description: Optional[str] = None
    status: Optional[str] = Field(None, choices=["active", "paused", "completed"])


class ProjectSearchRequest(BaseModel):
    """Schema for searching projects."""
    query: str = Field(..., min_length=1, max_length=200)

