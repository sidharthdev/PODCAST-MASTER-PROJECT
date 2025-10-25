"""
Pydantic schemas for audio processing requests and responses.
"""

from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List
from datetime import datetime


class AudioProcessingRequest(BaseModel):
    """Request schema for audio processing."""
    
    file_id: str = Field(..., description="Unique file identifier")
    file_format: str = Field(..., description="Audio file format")
    genre: str = Field(default="general", description="Mastering genre preset")
    noise_reduction: bool = Field(default=True, description="Apply noise reduction")
    custom_params: Optional[Dict[str, Any]] = Field(default=None, description="Custom mastering parameters")


class AudioProcessingResponse(BaseModel):
    """Response schema for audio processing."""
    
    job_id: str = Field(..., description="Unique job identifier")
    file_id: str = Field(..., description="Original file identifier")
    status: str = Field(..., description="Processing status")
    message: str = Field(..., description="Status message")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="Job creation time")


class AudioAnalysis(BaseModel):
    """Schema for audio analysis results."""
    
    file_id: str = Field(..., description="File identifier")
    duration: float = Field(..., description="Audio duration in seconds")
    sample_rate: int = Field(..., description="Sample rate")
    channels: int = Field(..., description="Number of channels")
    rms: float = Field(..., description="RMS level")
    peak: float = Field(..., description="Peak level")
    peak_db: float = Field(..., description="Peak level in dB")
    rms_db: float = Field(..., description="RMS level in dB")
    spectral_centroid: float = Field(..., description="Spectral centroid")
    zero_crossing_rate: float = Field(..., description="Zero crossing rate")
    mfcc_features: List[float] = Field(..., description="MFCC feature vector")
    silence_segments: List[Dict[str, float]] = Field(..., description="Silence segments")
    analysis_timestamp: datetime = Field(default_factory=datetime.utcnow, description="Analysis timestamp")


class UserCreate(BaseModel):
    """Schema for user registration."""
    
    email: str = Field(..., description="User email address")
    password: str = Field(..., min_length=6, description="User password")
    full_name: Optional[str] = Field(None, description="User full name")


class UserLogin(BaseModel):
    """Schema for user login."""
    
    email: str = Field(..., description="User email address")
    password: str = Field(..., description="User password")


class TokenResponse(BaseModel):
    """Schema for authentication token response."""
    
    access_token: str = Field(..., description="JWT access token")
    token_type: str = Field(default="bearer", description="Token type")
    user_id: str = Field(..., description="User identifier")
    email: str = Field(..., description="User email address")


class JobStatus(BaseModel):
    """Schema for job status response."""
    
    job_id: str = Field(..., description="Job identifier")
    status: str = Field(..., description="Job status")
    progress: int = Field(..., ge=0, le=100, description="Processing progress percentage")
    message: Optional[str] = Field(None, description="Status message")
    created_at: datetime = Field(..., description="Job creation time")
    updated_at: datetime = Field(..., description="Last update time")
    completed_at: Optional[datetime] = Field(None, description="Completion time")
    error_message: Optional[str] = Field(None, description="Error message if failed")



