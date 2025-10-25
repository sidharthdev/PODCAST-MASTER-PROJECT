"""
Authentication API routes.

This module provides endpoints for user authentication,
registration, and session management.
"""

from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Optional
import jwt
from datetime import datetime, timedelta

from ..config import settings
from ..models.user import User, get_user_by_email, create_user
from ..schemas.audio import UserCreate, UserLogin, TokenResponse


router = APIRouter()
security = HTTPBearer()


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """
    Create JWT access token.
    
    Args:
        data: Token payload data
        expires_delta: Token expiration time
        
    Returns:
        JWT token string
    """
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.access_token_expire_minutes)
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.secret_key, algorithm=settings.algorithm)
    return encoded_jwt


def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """
    Verify JWT token.
    
    Args:
        credentials: HTTP authorization credentials
        
    Returns:
        Token payload
    """
    try:
        payload = jwt.decode(
            credentials.credentials, 
            settings.secret_key, 
            algorithms=[settings.algorithm]
        )
        return payload
    except jwt.PyJWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )


@router.post("/register", response_model=TokenResponse)
async def register_user(user_data: UserCreate):
    """
    Register a new user.
    
    Args:
        user_data: User registration data
        
    Returns:
        Access token and user info
    """
    # Check if user already exists
    existing_user = get_user_by_email(user_data.email)
    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )
    
    # Create new user
    user = create_user(
        email=user_data.email,
        password=user_data.password,  # In production, hash this
        full_name=user_data.full_name
    )
    
    # Create access token
    access_token = create_access_token(data={"sub": user.email})
    
    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
        user_id=user.id,
        email=user.email
    )


@router.post("/login", response_model=TokenResponse)
async def login_user(login_data: UserLogin):
    """
    Login user and return access token.
    
    Args:
        login_data: User login data
        
    Returns:
        Access token and user info
    """
    # Get user by email
    user = get_user_by_email(login_data.email)
    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )
    
    # Verify password (in production, use proper password hashing)
    if user.password != login_data.password:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )
    
    # Create access token
    access_token = create_access_token(data={"sub": user.email})
    
    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
        user_id=user.id,
        email=user.email
    )


@router.get("/me")
async def get_current_user_info(token_payload: dict = Depends(verify_token)):
    """
    Get current user information.
    
    Args:
        token_payload: JWT token payload
        
    Returns:
        Current user information
    """
    email = token_payload.get("sub")
    if not email:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )
    
    user = get_user_by_email(email)
    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    
    return {
        "user_id": user.id,
        "email": user.email,
        "full_name": user.full_name,
        "created_at": user.created_at
    }


@router.post("/refresh")
async def refresh_token(token_payload: dict = Depends(verify_token)):
    """
    Refresh access token.
    
    Args:
        token_payload: Current JWT token payload
        
    Returns:
        New access token
    """
    email = token_payload.get("sub")
    if not email:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )
    
    # Create new access token
    access_token = create_access_token(data={"sub": email})
    
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }



