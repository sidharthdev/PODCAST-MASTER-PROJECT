"""
Tests for API functionality.

This module contains unit tests for the FastAPI backend
including authentication, audio processing endpoints, and error handling.
"""

import pytest
import tempfile
import os
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock

from backend.main import app
from backend.config import settings


class TestAudioEndpoints:
    """Test cases for audio processing endpoints."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.client = TestClient(app)
        self.test_audio_data = b"fake audio data"
    
    def test_health_check(self):
        """Test health check endpoint."""
        response = self.client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "version" in data
    
    @patch('backend.routes.audio.get_current_user')
    def test_upload_audio_success(self, mock_get_user):
        """Test successful audio upload."""
        mock_get_user.return_value = {"user_id": "test_user", "email": "test@example.com"}
        
        with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as temp_file:
            temp_file.write(self.test_audio_data)
            temp_file.flush()
            
            with open(temp_file.name, 'rb') as f:
                response = self.client.post(
                    "/api/v1/audio/upload",
                    files={"file": ("test.wav", f, "audio/wav")}
                )
        
        assert response.status_code == 200
        data = response.json()
        assert "file_id" in data
        assert "filename" in data
        assert data["status"] == "uploaded"
        
        # Clean up
        os.unlink(temp_file.name)
    
    @patch('backend.routes.audio.get_current_user')
    def test_upload_audio_invalid_format(self, mock_get_user):
        """Test audio upload with invalid format."""
        mock_get_user.return_value = {"user_id": "test_user", "email": "test@example.com"}
        
        with tempfile.NamedTemporaryFile(suffix='.txt', delete=False) as temp_file:
            temp_file.write(b"not audio data")
            temp_file.flush()
            
            with open(temp_file.name, 'rb') as f:
                response = self.client.post(
                    "/api/v1/audio/upload",
                    files={"file": ("test.txt", f, "text/plain")}
                )
        
        assert response.status_code == 400
        data = response.json()
        assert "Unsupported file format" in data["detail"]
        
        # Clean up
        os.unlink(temp_file.name)
    
    @patch('backend.routes.audio.get_current_user')
    def test_process_audio(self, mock_get_user):
        """Test audio processing endpoint."""
        mock_get_user.return_value = {"user_id": "test_user", "email": "test@example.com"}
        
        # Create a test file first
        test_file_path = os.path.join(settings.upload_dir, "test_file.wav")
        os.makedirs(settings.upload_dir, exist_ok=True)
        with open(test_file_path, 'wb') as f:
            f.write(self.test_audio_data)
        
        try:
            response = self.client.post(
                "/api/v1/audio/process",
                json={
                    "file_id": "test_file",
                    "file_format": "wav",
                    "genre": "true_crime",
                    "noise_reduction": True
                }
            )
            
            assert response.status_code == 200
            data = response.json()
            assert "job_id" in data
            assert data["file_id"] == "test_file"
            assert data["status"] == "processing"
            
        finally:
            # Clean up
            if os.path.exists(test_file_path):
                os.unlink(test_file_path)
    
    @patch('backend.routes.audio.get_current_user')
    def test_process_audio_file_not_found(self, mock_get_user):
        """Test audio processing with non-existent file."""
        mock_get_user.return_value = {"user_id": "test_user", "email": "test@example.com"}
        
        response = self.client.post(
            "/api/v1/audio/process",
            json={
                "file_id": "nonexistent",
                "file_format": "wav",
                "genre": "true_crime"
            }
        )
        
        assert response.status_code == 404
        data = response.json()
        assert "File not found" in data["detail"]
    
    @patch('backend.routes.audio.get_current_user')
    def test_get_processing_status(self, mock_get_user):
        """Test getting processing status."""
        mock_get_user.return_value = {"user_id": "test_user", "email": "test@example.com"}
        
        response = self.client.get("/api/v1/audio/status/test_job_id")
        
        assert response.status_code == 200
        data = response.json()
        assert "job_id" in data
        assert "status" in data
        assert "progress" in data
    
    def test_get_available_genres(self):
        """Test getting available genres."""
        response = self.client.get("/api/v1/audio/genres")
        
        assert response.status_code == 200
        data = response.json()
        assert "genres" in data
        assert "descriptions" in data
        assert isinstance(data["genres"], list)
        assert isinstance(data["descriptions"], dict)


class TestAuthEndpoints:
    """Test cases for authentication endpoints."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.client = TestClient(app)
    
    def test_register_user(self):
        """Test user registration."""
        response = self.client.post(
            "/api/v1/auth/register",
            json={
                "email": "test@example.com",
                "password": "testpassword",
                "full_name": "Test User"
            }
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert "token_type" in data
        assert data["email"] == "test@example.com"
    
    def test_register_duplicate_user(self):
        """Test registering duplicate user."""
        # Register first user
        self.client.post(
            "/api/v1/auth/register",
            json={
                "email": "test@example.com",
                "password": "testpassword",
                "full_name": "Test User"
            }
        )
        
        # Try to register same user again
        response = self.client.post(
            "/api/v1/auth/register",
            json={
                "email": "test@example.com",
                "password": "testpassword",
                "full_name": "Test User"
            }
        )
        
        assert response.status_code == 400
        data = response.json()
        assert "Email already registered" in data["detail"]
    
    def test_login_user(self):
        """Test user login."""
        # Register user first
        self.client.post(
            "/api/v1/auth/register",
            json={
                "email": "test@example.com",
                "password": "testpassword",
                "full_name": "Test User"
            }
        )
        
        # Login user
        response = self.client.post(
            "/api/v1/auth/login",
            json={
                "email": "test@example.com",
                "password": "testpassword"
            }
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert data["email"] == "test@example.com"
    
    def test_login_invalid_credentials(self):
        """Test login with invalid credentials."""
        response = self.client.post(
            "/api/v1/auth/login",
            json={
                "email": "nonexistent@example.com",
                "password": "wrongpassword"
            }
        )
        
        assert response.status_code == 401
        data = response.json()
        assert "Invalid credentials" in data["detail"]
    
    def test_get_current_user(self):
        """Test getting current user info."""
        # Register and login user
        register_response = self.client.post(
            "/api/v1/auth/register",
            json={
                "email": "test@example.com",
                "password": "testpassword",
                "full_name": "Test User"
            }
        )
        
        token = register_response.json()["access_token"]
        
        # Get current user info
        response = self.client.get(
            "/api/v1/auth/me",
            headers={"Authorization": f"Bearer {token}"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["email"] == "test@example.com"
        assert data["full_name"] == "Test User"
    
    def test_get_current_user_invalid_token(self):
        """Test getting current user with invalid token."""
        response = self.client.get(
            "/api/v1/auth/me",
            headers={"Authorization": "Bearer invalid_token"}
        )
        
        assert response.status_code == 401
        data = response.json()
        assert "Could not validate credentials" in data["detail"]


class TestErrorHandling:
    """Test cases for error handling."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.client = TestClient(app)
    
    def test_upload_without_authentication(self):
        """Test upload without authentication."""
        response = self.client.post("/api/v1/audio/upload")
        assert response.status_code == 401
    
    def test_process_without_authentication(self):
        """Test processing without authentication."""
        response = self.client.post(
            "/api/v1/audio/process",
            json={
                "file_id": "test",
                "file_format": "wav"
            }
        )
        assert response.status_code == 401
    
    def test_invalid_json_request(self):
        """Test request with invalid JSON."""
        response = self.client.post(
            "/api/v1/audio/process",
            data="invalid json"
        )
        assert response.status_code == 422


class TestCORS:
    """Test cases for CORS functionality."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.client = TestClient(app)
    
    def test_cors_headers(self):
        """Test CORS headers in response."""
        response = self.client.options("/health")
        assert response.status_code == 200
        # CORS headers should be present
        assert "access-control-allow-origin" in response.headers


if __name__ == "__main__":
    pytest.main([__file__])



