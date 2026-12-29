"""Report-related Pydantic schemas."""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class ReportConfig(BaseModel):
    """Schema for report generation configuration."""
    type: str = Field(..., choices=["summary", "comprehensive"], description="Report type")
    papers_to_include: Optional[List[str]] = None  # Paper IDs to include
    format: str = Field(default="markdown", choices=["markdown", "pdf"], description="Output format")
    date_range_from: Optional[datetime] = None
    date_range_to: Optional[datetime] = None


class ReportResponse(BaseModel):
    """Schema for report response."""
    report_id: str
    title: str
    generated_at: datetime
    download_url: str
    file_type: str

