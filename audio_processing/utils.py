"""
Utility functions for audio processing.

This module provides helper functions for file I/O, audio analysis,
and common audio processing tasks.
"""

import os
import librosa
import numpy as np
import soundfile as sf
from typing import Tuple, List, Dict, Optional
import json
from pathlib import Path


class AudioUtils:
    """Utility functions for audio processing."""
    
    @staticmethod
    def load_audio(file_path: str, sample_rate: int = 44100) -> Tuple[np.ndarray, int]:
        """
        Load audio file with error handling.
        
        Args:
            file_path: Path to audio file
            sample_rate: Target sample rate
            
        Returns:
            Tuple of (audio_array, sample_rate)
        """
        try:
            audio, sr = librosa.load(file_path, sr=sample_rate)
            return audio, sr
        except Exception as e:
            raise ValueError(f"Error loading audio file {file_path}: {e}")
    
    @staticmethod
    def save_audio(
        audio: np.ndarray, 
        file_path: str, 
        sample_rate: int = 44100,
        format: str = 'WAV'
    ) -> bool:
        """
        Save audio file with error handling.
        
        Args:
            audio: Audio array to save
            file_path: Output file path
            sample_rate: Sample rate
            format: Audio format
            
        Returns:
            True if successful, False otherwise
        """
        try:
            sf.write(file_path, audio, sample_rate, format=format)
            return True
        except Exception as e:
            print(f"Error saving audio file {file_path}: {e}")
            return False
    
    @staticmethod
    def get_audio_info(file_path: str) -> Dict:
        """
        Get audio file information.
        
        Args:
            file_path: Path to audio file
            
        Returns:
            Dictionary with audio information
        """
        try:
            info = sf.info(file_path)
            return {
                'sample_rate': info.samplerate,
                'channels': info.channels,
                'duration': info.duration,
                'frames': info.frames,
                'format': info.format,
                'subtype': info.subtype
            }
        except Exception as e:
            raise ValueError(f"Error getting audio info for {file_path}: {e}")
    
    @staticmethod
    def analyze_audio(audio: np.ndarray, sample_rate: int) -> Dict:
        """
        Analyze audio characteristics.
        
        Args:
            audio: Audio array
            sample_rate: Sample rate
            
        Returns:
            Dictionary with audio analysis
        """
        # Basic statistics
        rms = np.sqrt(np.mean(audio**2))
        peak = np.max(np.abs(audio))
        
        # Spectral analysis
        spectral_centroids = librosa.feature.spectral_centroid(y=audio, sr=sample_rate)
        spectral_rolloff = librosa.feature.spectral_rolloff(y=audio, sr=sample_rate)
        zero_crossing_rate = librosa.feature.zero_crossing_rate(audio)
        
        # MFCC features
        mfccs = librosa.feature.mfcc(y=audio, sr=sample_rate, n_mfcc=13)
        
        return {
            'rms': float(rms),
            'peak': float(peak),
            'peak_db': float(20 * np.log10(peak + 1e-10)),
            'rms_db': float(20 * np.log10(rms + 1e-10)),
            'spectral_centroid_mean': float(np.mean(spectral_centroids)),
            'spectral_rolloff_mean': float(np.mean(spectral_rolloff)),
            'zero_crossing_rate_mean': float(np.mean(zero_crossing_rate)),
            'mfcc_mean': [float(x) for x in np.mean(mfccs, axis=1)]
        }
    
    @staticmethod
    def detect_silence(
        audio: np.ndarray, 
        threshold: float = 0.01,
        min_duration: float = 0.5
    ) -> List[Tuple[float, float]]:
        """
        Detect silence segments in audio.
        
        Args:
            audio: Audio array
            threshold: Silence threshold
            min_duration: Minimum silence duration in seconds
            
        Returns:
            List of (start, end) tuples for silence segments
        """
        # Find silence regions
        silence_mask = np.abs(audio) < threshold
        
        # Find silence segments
        silence_segments = []
        in_silence = False
        start_time = 0
        
        for i, is_silent in enumerate(silence_mask):
            if is_silent and not in_silence:
                start_time = i
                in_silence = True
            elif not is_silent and in_silence:
                duration = (i - start_time) / len(audio)
                if duration >= min_duration:
                    silence_segments.append((start_time / len(audio), i / len(audio)))
                in_silence = False
        
        return silence_segments
    
    @staticmethod
    def trim_silence(
        audio: np.ndarray, 
        sample_rate: int,
        top_db: float = 20.0
    ) -> np.ndarray:
        """
        Trim silence from beginning and end of audio.
        
        Args:
            audio: Audio array
            sample_rate: Sample rate
            top_db: Silence threshold in dB
            
        Returns:
            Trimmed audio array
        """
        return librosa.effects.trim(audio, top_db=top_db)[0]
    
    @staticmethod
    def normalize_audio(audio: np.ndarray, target_level: float = 0.95) -> np.ndarray:
        """
        Normalize audio to target level.
        
        Args:
            audio: Audio array
            target_level: Target peak level (0.0-1.0)
            
        Returns:
            Normalized audio array
        """
        peak = np.max(np.abs(audio))
        if peak > 0:
            return audio * (target_level / peak)
        return audio
    
    @staticmethod
    def create_audio_preview(
        audio: np.ndarray, 
        sample_rate: int,
        duration: float = 30.0
    ) -> np.ndarray:
        """
        Create a preview of audio (first N seconds).
        
        Args:
            audio: Audio array
            sample_rate: Sample rate
            duration: Preview duration in seconds
            
        Returns:
            Preview audio array
        """
        max_samples = int(duration * sample_rate)
        return audio[:max_samples]
    
    @staticmethod
    def save_analysis_report(
        analysis: Dict, 
        output_path: str
    ) -> bool:
        """
        Save audio analysis report to JSON file.
        
        Args:
            analysis: Analysis results dictionary
            output_path: Path to save report
            
        Returns:
            True if successful, False otherwise
        """
        try:
            with open(output_path, 'w') as f:
                json.dump(analysis, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving analysis report: {e}")
            return False



