"""Note-related Pydantic schemas."""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class Note(BaseModel):
    """Schema for a research note."""
    id: str
    title: str = Field(..., min_length=1, max_length=500)
    content: str
    related_to: Optional[str] = None  # Could be paper_id or project_id
    created_at: datetime
    updated_at: Optional[datetime] = None


class NoteCreate(BaseModel):
    """Schema for creating a note."""
    title: str = Field(..., min_length=1, max_length=500)
    content: str


class NoteUpdate(BaseModel):
    """Schema for updating a note."""
    title: Optional[str] = Field(None, min_length=1, max_length=500)
    content: Optional[str] = None

