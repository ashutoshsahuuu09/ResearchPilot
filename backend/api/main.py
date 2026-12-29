"""
ResearchPilot - AI-Powered Research Assistant Platform
Backend API with FastAPI

Core endpoints for authentication, research assistant, paper discovery, documents,
projects, notes, and report generation.
"""
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import uvicorn

# Configure CORS
app = FastAPI(
    title="ResearchPilot API",
    description="AI-Powered Research Assistant Platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Import routers
from api.routers import auth, research, papers, documents, projects, notes, reports

# Register routes
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(research.router, prefix="/api/research", tags=["Research Assistant"])
app.include_router(papers.router, prefix="/api/papers", tags=["Paper Discovery"])
app.include_router(documents.router, prefix="/api/documents", tags=["Documents"])
app.include_router(projects.router, prefix="/api/projects", tags=["Projects"])
app.include_router(notes.router, prefix="/api/notes", tags=["Notes"])
app.include_router(reports.router, prefix="/api/reports", tags=["Reports"])

# Error handling middleware
@app.exception_handler(Exception)
async def global_exception_handler(request):
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "message": "An unexpected error occurred"
        }
    )


@app.get("/")
async def root():
    return {
        "name": "ResearchPilot API",
        "version": "1.0.0",
        "description": "AI-Powered Research Assistant Platform",
        "docs": "/docs"
    }


if __name__ == "__main__":
    uvicorn.run("api.main:app", host="0.0.0.0", port=8000, reload=True)
