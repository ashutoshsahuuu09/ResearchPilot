"""Research-related Pydantic schemas."""
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class ResearchRequest(BaseModel):
    """Schema for AI research request."""
    query: str = Field(..., min_length=1, max_length=2000)
    topics: Optional[List[str]] = Field(default=None, description="Specific research topics")
    sources: int = Field(default=5, ge=1, le=50, description="Number of sources requested")
    format: str = Field(default="text", choices=["text", "summary", "outline"], description="Output format")


class ResearchResponse(BaseModel):
    """Schema for research results."""
    query: str
    results: List[dict]  # Each result has title, summary, url fields
    sources_count: int
    formatted_at: datetime


class ResearchSession(BaseModel):
    """Schema for creating a research session."""
    query: str = Field(..., min_length=1)
    topics: Optional[List[str]] = None
    sources_requested: int = Field(default=5, ge=1, le=50)
    format: str = Field(default="text", choices=["text", "summary", "outline"])


class ResearchSessionResponse(BaseModel):
    """Schema for research session response."""
    session_id: str
    status: str  # "running", "completed", "cancelled"
    progress: int  # percentage
    results_available: bool

