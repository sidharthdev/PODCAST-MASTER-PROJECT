"""
Configuration settings for the podcast mastering application.
"""

from typing import List
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """Application settings loaded from environment variables or defaults."""

    # --- App config ---
    app_name: str = Field("Podcast Mastering API", env="APP_NAME")
    version: str = Field("1.0.0", env="APP_VERSION")
    debug: bool = Field(False, env="DEBUG")

    # --- Database ---
    database_url: str = Field(
        "postgresql://user:password@localhost:5432/podcast_mastering",
        env="DATABASE_URL"
    )
    supabase_url: str = Field("", env="SUPABASE_URL")
    supabase_key: str = Field("", env="SUPABASE_KEY")

    # --- Audio processing ---
    cloudbounce_api_key: str = Field("", env="CLOUDBOUNCE_API_KEY")
    cloudbounce_api_secret: str = Field("", env="CLOUDBOUNCE_API_SECRET")
    max_file_size: int = Field(100 * 1024 * 1024, env="MAX_FILE_SIZE")  # 100MB
    allowed_audio_formats: List[str] = ["wav", "mp3", "flac", "aiff", "m4a"]

    # --- Cloud storage ---
    aws_access_key_id: str = Field("", env="AWS_ACCESS_KEY_ID")
    aws_secret_access_key: str = Field("", env="AWS_SECRET_ACCESS_KEY")
    aws_s3_bucket: str = Field("", env="AWS_S3_BUCKET")
    cloudinary_url: str = Field("", env="CLOUDINARY_URL")

    # --- Security ---
    secret_key: str = Field("devsecret123", env="SECRET_KEY")
    algorithm: str = Field("HS256", env="ALGORITHM")
    access_token_expire_minutes: int = Field(30, env="ACCESS_TOKEN_EXPIRE_MINUTES")

    # --- CORS ---
    allowed_origins: List[str] = ["http://localhost:3000", "http://localhost:8000"]

    # --- File paths ---
    upload_dir: str = Field("uploads", env="UPLOAD_DIR")
    processed_dir: str = Field("processed", env="PROCESSED_DIR")
    temp_dir: str = Field("temp", env="TEMP_DIR")

    class Config:
        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings()