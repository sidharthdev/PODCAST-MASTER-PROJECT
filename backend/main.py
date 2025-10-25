"""
FastAPI application entry point for podcast mastering API.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
import uvicorn
import os
from pathlib import Path

from .config import settings
from .routes import auth
from .models import user


def create_app() -> FastAPI:
    """Create and configure FastAPI application."""

    app_mode = os.getenv("APP_MODE", "dev")

title_suffix = "🚧 DEV MODE" if app_mode == "dev" else "🔒 PROD MODE"
description = (
    "This is the **development** API. Authentication may be disabled for testing."
    if app_mode == "dev"
    else "This is the **production** API. Authentication is required."
)

app = FastAPI(
    title=f"{settings.app_name} ({title_suffix})",
    version=settings.version,
    debug=settings.debug,
    docs_url="/docs",
    redoc_url="/redoc",
    description=description
)

    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.allowed_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Add trusted host middleware
    app.add_middleware(
        TrustedHostMiddleware,
        allowed_hosts=["localhost", "127.0.0.1", "*.herokuapp.com"]
    )

    # Create necessary directories
    create_directories()

    # Decide which audio router to load
    app_mode = os.getenv("APP_MODE", "dev")  # default to dev
    if app_mode == "prod":
        from .routes import audio as audio_router   # your full-featured router with auth
    else:
        from .routes import audio_dev as audio_router  # your stripped-down dev router

    # Include routers
    app.include_router(audio_router.router, prefix="/api/v1/audio", tags=[f"audio ({app_mode})"])
    app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])

    # Health check endpoint
    @app.get("/health")
    async def health_check():
        """Health check endpoint."""
        return {"status": "healthy", "version": settings.version, "mode": app_mode}

    return app


def create_directories():
    """Create necessary directories for file storage."""
    directories = [
        settings.upload_dir,
        settings.processed_dir,
        settings.temp_dir
    ]
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)


# Create app instance
app = create_app()

if __name__ == "__main__":
    uvicorn.run(
        "backend.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.debug
    )