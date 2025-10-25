"""
FastAPI backend for podcast mastering application.

This module provides the REST API for audio processing,
user authentication, and file management.
"""

from .main import app, create_app

__all__ = ['app', 'create_app']