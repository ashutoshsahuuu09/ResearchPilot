"""Document-related Pydantic schemas."""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class Document(BaseModel):
    """Schema for a research document."""
    id: str
    title: str = Field(..., min_length=1, max_length=500)
    file_url: str
    file_type: str
    file_size: int  # in bytes
    uploaded_at: datetime
    user_id: str


class DocumentUploadResponse(BaseModel):
    """Schema for document upload response."""
    document_id: str
    file_name: str
    file_type: str
    file_size: int
    download_url: str


class DocumentUpdate(BaseModel):
    """Schema for updating a document."""
    title: Optional[str] = Field(None, min_length=1, max_length=500)

