"""
Tests for audio processing functionality.

This module contains unit tests for the audio processing
components including noise reduction, mastering, and utilities.
"""

import pytest
import numpy as np
import tempfile
import os
from pathlib import Path

from audio_processing import NoiseReducer, AudioMaster, AudioUtils
from audio_processing.genre_presets import GenrePresets


class TestNoiseReducer:
    """Test cases for noise reduction functionality."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.noise_reducer = NoiseReducer()
        self.sample_audio = np.random.randn(44100)  # 1 second of audio
    
    def test_noise_reduction(self):
        """Test basic noise reduction."""
        reduced_audio = self.noise_reducer.reduce_noise(self.sample_audio)
        
        assert len(reduced_audio) == len(self.sample_audio)
        assert isinstance(reduced_audio, np.ndarray)
    
    def test_spectral_gating(self):
        """Test spectral gating."""
        gated_audio = self.noise_reducer.spectral_gating(self.sample_audio)
        
        assert len(gated_audio) == len(self.sample_audio)
        assert isinstance(gated_audio, np.ndarray)
    
    def test_adaptive_noise_reduction(self):
        """Test adaptive noise reduction."""
        reduced_audio = self.noise_reducer.adaptive_noise_reduction(self.sample_audio)
        
        assert len(reduced_audio) == len(self.sample_audio)
        assert isinstance(reduced_audio, np.ndarray)


class TestAudioMaster:
    """Test cases for audio mastering functionality."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.audio_master = AudioMaster()
        self.sample_audio = np.random.randn(44100)  # 1 second of audio
    
    def test_eq_application(self):
        """Test EQ application."""
        eq_params = {
            'highpass_freq': 80.0,
            'lowpass_freq': 15000.0,
            'bands': [(1000, 2, 1.0)]
        }
        
        eq_audio = self.audio_master.apply_eq(self.sample_audio, eq_params)
        
        assert len(eq_audio) == len(self.sample_audio)
        assert isinstance(eq_audio, np.ndarray)
    
    def test_compression(self):
        """Test compression application."""
        compressed_audio = self.audio_master.apply_compression(
            self.sample_audio,
            threshold=-12.0,
            ratio=3.0
        )
        
        assert len(compressed_audio) == len(self.sample_audio)
        assert isinstance(compressed_audio, np.ndarray)
    
    def test_limiting(self):
        """Test peak limiting."""
        limited_audio = self.audio_master.apply_limiting(
            self.sample_audio,
            ceiling=-0.1
        )
        
        assert len(limited_audio) == len(self.sample_audio)
        assert isinstance(limited_audio, np.ndarray)
        assert np.max(np.abs(limited_audio)) <= 0.1
    
    def test_loudness_normalization(self):
        """Test loudness normalization."""
        normalized_audio = self.audio_master.normalize_loudness(
            self.sample_audio,
            target_lufs=-16.0
        )
        
        assert len(normalized_audio) == len(self.sample_audio)
        assert isinstance(normalized_audio, np.ndarray)
    
    def test_master_audio(self):
        """Test complete mastering pipeline."""
        mastered_audio = self.audio_master.master_audio(
            self.sample_audio,
            genre="general"
        )
        
        assert len(mastered_audio) == len(self.sample_audio)
        assert isinstance(mastered_audio, np.ndarray)


class TestAudioUtils:
    """Test cases for audio utility functions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.audio_utils = AudioUtils()
        self.sample_audio = np.random.randn(44100)
        self.sample_rate = 44100
    
    def test_analyze_audio(self):
        """Test audio analysis."""
        analysis = self.audio_utils.analyze_audio(self.sample_audio, self.sample_rate)
        
        assert isinstance(analysis, dict)
        assert 'rms' in analysis
        assert 'peak' in analysis
        assert 'spectral_centroid_mean' in analysis
        assert 'mfcc_mean' in analysis
    
    def test_detect_silence(self):
        """Test silence detection."""
        # Create audio with silence
        audio_with_silence = np.concatenate([
            np.zeros(1000),  # Silence
            self.sample_audio[:1000],  # Audio
            np.zeros(1000)   # Silence
        ])
        
        silence_segments = self.audio_utils.detect_silence(audio_with_silence)
        
        assert isinstance(silence_segments, list)
        # Should detect silence at beginning and end
        assert len(silence_segments) >= 1
    
    def test_trim_silence(self):
        """Test silence trimming."""
        # Create audio with silence
        audio_with_silence = np.concatenate([
            np.zeros(1000),  # Silence
            self.sample_audio[:1000],  # Audio
            np.zeros(1000)   # Silence
        ])
        
        trimmed_audio = self.audio_utils.trim_silence(audio_with_silence, self.sample_rate)
        
        assert len(trimmed_audio) < len(audio_with_silence)
        assert isinstance(trimmed_audio, np.ndarray)
    
    def test_normalize_audio(self):
        """Test audio normalization."""
        normalized_audio = self.audio_utils.normalize_audio(self.sample_audio, 0.5)
        
        assert len(normalized_audio) == len(self.sample_audio)
        assert isinstance(normalized_audio, np.ndarray)
        assert np.max(np.abs(normalized_audio)) <= 0.5
    
    def test_create_audio_preview(self):
        """Test audio preview creation."""
        preview = self.audio_utils.create_audio_preview(
            self.sample_audio,
            self.sample_rate,
            duration=1.0
        )
        
        assert len(preview) <= len(self.sample_audio)
        assert isinstance(preview, np.ndarray)


class TestGenrePresets:
    """Test cases for genre presets."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.genre_presets = GenrePresets()
    
    def test_get_preset(self):
        """Test getting genre preset."""
        preset = self.genre_presets.get_preset("true_crime")
        
        assert isinstance(preset, dict)
        assert 'eq' in preset
        assert 'compression' in preset
        assert 'limiting' in preset
        assert 'loudness' in preset
    
    def test_list_genres(self):
        """Test listing available genres."""
        genres = self.genre_presets.list_genres()
        
        assert isinstance(genres, list)
        assert 'true_crime' in genres
        assert 'comedy' in genres
        assert 'business' in genres
        assert 'general' in genres
    
    def test_unknown_genre(self):
        """Test handling of unknown genre."""
        preset = self.genre_presets.get_preset("unknown_genre")
        
        # Should return general preset
        assert isinstance(preset, dict)
        assert 'eq' in preset


class TestAudioProcessingIntegration:
    """Integration tests for audio processing pipeline."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.noise_reducer = NoiseReducer()
        self.audio_master = AudioMaster()
        self.sample_audio = np.random.randn(44100)
    
    def test_full_processing_pipeline(self):
        """Test complete audio processing pipeline."""
        # Apply noise reduction
        reduced_audio = self.noise_reducer.reduce_noise(self.sample_audio)
        
        # Apply mastering
        mastered_audio = self.audio_master.master_audio(
            reduced_audio,
            genre="true_crime"
        )
        
        assert len(mastered_audio) == len(self.sample_audio)
        assert isinstance(mastered_audio, np.ndarray)
    
    def test_file_processing(self):
        """Test file processing with temporary files."""
        with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as temp_file:
            temp_path = temp_file.name
        
        try:
            # Save sample audio to file
            import soundfile as sf
            sf.write(temp_path, self.sample_audio, 44100)
            
            # Test noise reduction on file
            success = self.noise_reducer.process_file(
                temp_path,
                temp_path.replace('.wav', '_processed.wav')
            )
            
            assert success
            
        finally:
            # Clean up temporary files
            if os.path.exists(temp_path):
                os.unlink(temp_path)
            processed_path = temp_path.replace('.wav', '_processed.wav')
            if os.path.exists(processed_path):
                os.unlink(processed_path)


if __name__ == "__main__":
    pytest.main([__file__])



