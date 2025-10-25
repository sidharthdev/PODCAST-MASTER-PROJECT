"""
User model and authentication functions.

This module provides user data models and authentication
utilities for the podcast mastering application.
"""

from sqlalchemy import Column, Integer, String, DateTime, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from typing import Optional
import uuid

Base = declarative_base()


class User(Base):
    """User model for database."""
    
    __tablename__ = "users"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)
    full_name = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


# In-memory storage for demo purposes
# In production, use proper database
users_db = {}


def get_user_by_email(email: str) -> Optional[User]:
    """
    Get user by email address.
    
    Args:
        email: User email address
        
    Returns:
        User object if found, None otherwise
    """
    return users_db.get(email)


def create_user(email: str, password: str, full_name: str = None) -> User:
    """
    Create a new user.
    
    Args:
        email: User email address
        password: User password
        full_name: User full name
        
    Returns:
        Created user object
    """
    user = User(
        email=email,
        password=password,  # In production, hash this
        full_name=full_name
    )
    
    users_db[email] = user
    return user


def get_current_user(token_payload: dict) -> dict:
    """
    Get current user from token payload.
    
    Args:
        token_payload: JWT token payload
        
    Returns:
        Current user information
    """
    email = token_payload.get("sub")
    if not email:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    user = get_user_by_email(email)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return {
        "user_id": user.id,
        "email": user.email,
        "full_name": user.full_name
    }



