"""
Audio processing API routes.

This module provides endpoints for audio upload, processing,
mastering, and download functionality.
"""

from fastapi import APIRouter, UploadFile, File, HTTPException, Depends, BackgroundTasks
from fastapi.responses import FileResponse
from typing import Optional, List
import os
import uuid
from pathlib import Path
import asyncio

from ..config import settings
from ..services.audio_service import AudioService
from ..schemas.audio import AudioProcessingRequest, AudioProcessingResponse, AudioAnalysis
from ..models.user import get_current_user


router = APIRouter()


@router.post("/upload", response_model=dict)
async def upload_audio(
    file: UploadFile = File(...),
     current_user: dict = Depends(get_current_user)

   
):
   



    """
    Upload audio file for processing.
    
    Args:
        file: Audio file to upload
        current_user: Current authenticated user
        
    Returns:
        Upload response with file ID
    """
    # Validate file type
    file_extension = file.filename.split('.')[-1].lower()
    if file_extension not in settings.allowed_audio_formats:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file format. Allowed: {settings.allowed_audio_formats}"
        )
    
    # Validate file size
    if file.size > settings.max_file_size:
        raise HTTPException(
            status_code=400,
            detail=f"File too large. Max size: {settings.max_file_size} bytes"
        )
    
    # Generate unique file ID
    file_id = str(uuid.uuid4())
    filename = f"{file_id}.{file_extension}"
    file_path = Path(settings.upload_dir) / filename
    
    try:
        # Save uploaded file
        with open(file_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
        
        return {
            "file_id": file_id,
            "filename": filename,
            "size": len(content),
            "status": "uploaded"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")


@router.post("/process", response_model=AudioProcessingResponse)
async def process_audio(
    request: AudioProcessingRequest,
    background_tasks: BackgroundTasks,
    current_user: dict = Depends(get_current_user)
):
    """
    Process audio file with specified parameters.
    
    Args:
        request: Audio processing request
        background_tasks: Background task handler
        current_user: Current authenticated user
        
    Returns:
        Processing response with job ID
    """
    # Validate file exists
    file_path = Path(settings.upload_dir) / f"{request.file_id}.{request.file_format}"
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="File not found")
    
    # Generate job ID
    job_id = str(uuid.uuid4())
    
    # Start background processing
    background_tasks.add_task(
        process_audio_background,
        job_id,
        str(file_path),
        request
    )
    
    return AudioProcessingResponse(
        job_id=job_id,
        file_id=request.file_id,
        status="processing",
        message="Audio processing started"
    )


@router.get("/status/{job_id}")
async def get_processing_status(
    job_id: str,
    current_user: dict = Depends(get_current_user)
):
    """
    Get processing status for a job.
    
    Args:
        job_id: Job ID to check
        current_user: Current authenticated user
        
    Returns:
        Processing status
    """
    # TODO: Implement job status tracking
    return {
        "job_id": job_id,
        "status": "processing",
        "progress": 50
    }


@router.get("/download/{file_id}")
async def download_processed_audio(
    file_id: str,
    current_user: dict = Depends(get_current_user)
):
    """
    Download processed audio file.
    
    Args:
        file_id: File ID to download
        current_user: Current authenticated user
        
    Returns:
        Processed audio file
    """
    # Look for processed file
    processed_dir = Path(settings.processed_dir)
    processed_files = list(processed_dir.glob(f"{file_id}*"))
    
    if not processed_files:
        raise HTTPException(status_code=404, detail="Processed file not found")
    
    return FileResponse(
        path=processed_files[0],
        filename=processed_files[0].name,
        media_type="audio/wav"
    )


@router.post("/analyze", response_model=AudioAnalysis)
async def analyze_audio(
    file_id: str,
    current_user: dict = Depends(get_current_user)
):
    """
    Analyze audio file characteristics.
    
    Args:
        file_id: File ID to analyze
        current_user: Current authenticated user
        
    Returns:
        Audio analysis results
    """
    # Find uploaded file
    upload_dir = Path(settings.upload_dir)
    uploaded_files = list(upload_dir.glob(f"{file_id}*"))
    
    if not uploaded_files:
        raise HTTPException(status_code=404, detail="File not found")
    
    try:
        # Initialize audio service
        audio_service = AudioService()
        
        # Analyze audio
        analysis = await audio_service.analyze_audio(str(uploaded_files[0]))
        
        return analysis
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@router.get("/genres")
async def get_available_genres():
    """
    Get list of available mastering genres.
    
    Returns:
        List of available genres
    """
    from ...audio_processing.genre_presets import GenrePresets
    
    presets = GenrePresets()
    return {
        "genres": presets.list_genres(),
        "descriptions": {
            "true_crime": "Optimized for dramatic storytelling",
            "comedy": "Energetic and punchy sound",
            "business": "Professional and clear dialogue",
            "general": "Balanced for all content types"
        }
    }


async def process_audio_background(
    job_id: str,
    file_path: str,
    request: AudioProcessingRequest
):
    """
    Background task for audio processing.
    
    Args:
        job_id: Job ID
        file_path: Path to input file
        request: Processing request
    """
    try:
        # Initialize audio service
        audio_service = AudioService()
        
        # Process audio
        output_path = await audio_service.process_audio(
            file_path=file_path,
            genre=request.genre,
            noise_reduction=request.noise_reduction,
            custom_params=request.custom_params
        )
        
        # TODO: Update job status in database
        print(f"Processing completed for job {job_id}")
        
    except Exception as e:
        print(f"Processing failed for job {job_id}: {str(e)}")
        # TODO: Update job status with error



