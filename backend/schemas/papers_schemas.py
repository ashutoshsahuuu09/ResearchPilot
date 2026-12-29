"""Paper-related Pydantic schemas."""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class Paper(BaseModel):
    """Schema for a research paper."""
    id: str
    title: str = Field(..., min_length=1, max_length=500)
    authors: List[str] = Field(default_factory=list)
    abstract: Optional[str] = None
    url: Optional[str] = None
    publication_date: Optional[datetime] = None
    created_at: datetime
    updated_at: Optional[datetime] = None


class PaperCreate(BaseModel):
    """Schema for creating a paper."""
    title: str = Field(..., min_length=1, max_length=500)
    authors: List[str] = Field(default_factory=list)
    abstract: Optional[str] = None
    url: Optional[str] = None


class PaperUpdate(BaseModel):
    """Schema for updating a paper."""
    title: Optional[str] = Field(None, max_length=500)
    authors: Optional[List[str]] = None
    abstract: Optional[str] = None
    url: Optional[str] = None


class PaperSearchRequest(BaseModel):
    """Schema for searching papers."""
    query: str = Field(..., min_length=1, max_length=200)
    keywords: Optional[List[str]] = None
    publication_date_from: Optional[datetime] = None
    publication_date_to: Optional[datetime] = None


class PaperSearchResponse(BaseModel):
    """Schema for paper search results."""
    total_count: int
    papers: List[Paper]

