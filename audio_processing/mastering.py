"""
Audio mastering module for podcast audio.

This module provides comprehensive mastering capabilities including:
- EQ adjustments
- Compression
- Limiting
- Loudness normalization
- Genre-specific presets
"""

import librosa
import numpy as np
from typing import Dict, List, Optional, Tuple
import soundfile as sf
from scipy import signal
from .genre_presets import GenrePresets


class AudioMaster:
    """Comprehensive audio mastering for podcast content."""
    
    def __init__(self, sample_rate: int = 44100):
        """
        Initialize the audio master.
        
        Args:
            sample_rate: Target sample rate for processing
        """
        self.sample_rate = sample_rate
        self.genre_presets = GenrePresets()
    
    def apply_eq(
        self, 
        audio: np.ndarray, 
        eq_params: Dict[str, float]
    ) -> np.ndarray:
        """
        Apply equalization to audio.
        
        Args:
            audio: Input audio array
            eq_params: EQ parameters (frequencies and gains)
            
        Returns:
            EQ'd audio array
        """
        # Design EQ filter
        nyquist = self.sample_rate / 2
        
        # High-pass filter
        if 'highpass_freq' in eq_params:
            sos = signal.butter(
                4, 
                eq_params['highpass_freq'] / nyquist, 
                btype='high', 
                output='sos'
            )
            audio = signal.sosfilt(sos, audio)
        
        # Low-pass filter
        if 'lowpass_freq' in eq_params:
            sos = signal.butter(
                4, 
                eq_params['lowpass_freq'] / nyquist, 
                btype='low', 
                output='sos'
            )
            audio = signal.sosfilt(sos, audio)
        
        # Parametric EQ bands
        for freq, gain, q in eq_params.get('bands', []):
            if gain != 0:
                # Apply parametric EQ
                b, a = signal.iirpeak(freq / nyquist, q)
                audio = audio + gain * signal.filtfilt(b, a, audio)
        
        return audio
    
    def apply_compression(
        self, 
        audio: np.ndarray, 
        threshold: float = -12.0,
        ratio: float = 4.0,
        attack: float = 0.003,
        release: float = 0.1
    ) -> np.ndarray:
        """
        Apply dynamic range compression.
        
        Args:
            audio: Input audio array
            threshold: Compression threshold in dB
            ratio: Compression ratio
            attack: Attack time in seconds
            release: Release time in seconds
            
        Returns:
            Compressed audio array
        """
        # Convert to dB
        audio_db = librosa.amplitude_to_db(np.abs(audio))
        
        # Calculate compression
        gain_reduction = np.maximum(0, audio_db - threshold) * (1 - 1/ratio)
        
        # Apply attack and release
        attack_samples = int(attack * self.sample_rate)
        release_samples = int(release * self.sample_rate)
        
        # Smooth gain reduction
        gain_reduction_smooth = np.zeros_like(gain_reduction)
        for i in range(1, len(gain_reduction)):
            if gain_reduction[i] > gain_reduction_smooth[i-1]:
                # Attack
                gain_reduction_smooth[i] = gain_reduction_smooth[i-1] + \
                    (gain_reduction[i] - gain_reduction_smooth[i-1]) / attack_samples
            else:
                # Release
                gain_reduction_smooth[i] = gain_reduction_smooth[i-1] - \
                    (gain_reduction_smooth[i-1] - gain_reduction[i]) / release_samples
        
        # Apply gain reduction
        gain_reduction_linear = librosa.db_to_amplitude(-gain_reduction_smooth)
        compressed_audio = audio * gain_reduction_linear
        
        return compressed_audio
    
    def apply_limiting(
        self, 
        audio: np.ndarray, 
        ceiling: float = -0.1
    ) -> np.ndarray:
        """
        Apply peak limiting.
        
        Args:
            audio: Input audio array
            ceiling: Limiting ceiling in dB
            
        Returns:
            Limited audio array
        """
        # Convert ceiling to linear
        ceiling_linear = librosa.db_to_amplitude(ceiling)
        
        # Apply soft limiting
        limited_audio = np.tanh(audio / ceiling_linear) * ceiling_linear
        
        return limited_audio
    
    def normalize_loudness(
        self, 
        audio: np.ndarray, 
        target_lufs: float = -16.0
    ) -> np.ndarray:
        """
        Normalize audio to target LUFS.
        
        Args:
            audio: Input audio array
            target_lufs: Target loudness in LUFS
            
        Returns:
            Loudness-normalized audio array
        """
        # Calculate current loudness (simplified)
        rms = np.sqrt(np.mean(audio**2))
        current_lufs = 20 * np.log10(rms) - 0.691
        
        # Calculate gain adjustment
        gain_db = target_lufs - current_lufs
        gain_linear = librosa.db_to_amplitude(gain_db)
        
        # Apply gain
        normalized_audio = audio * gain_linear
        
        return normalized_audio
    
    def master_audio(
        self, 
        audio: np.ndarray, 
        genre: str = "general",
        custom_params: Optional[Dict] = None
    ) -> np.ndarray:
        """
        Master audio with genre-specific presets.
        
        Args:
            audio: Input audio array
            genre: Genre for preset selection
            custom_params: Custom mastering parameters
            
        Returns:
            Mastered audio array
        """
        # Get genre-specific parameters
        if custom_params:
            params = custom_params
        else:
            params = self.genre_presets.get_preset(genre)
        
        # Apply EQ
        if 'eq' in params:
            audio = self.apply_eq(audio, params['eq'])
        
        # Apply compression
        if 'compression' in params:
            audio = self.apply_compression(audio, **params['compression'])
        
        # Apply limiting
        if 'limiting' in params:
            audio = self.apply_limiting(audio, **params['limiting'])
        
        # Normalize loudness
        if 'loudness' in params:
            audio = self.normalize_loudness(audio, **params['loudness'])
        
        return audio
    
    def process_file(
        self, 
        input_path: str, 
        output_path: str,
        genre: str = "general",
        custom_params: Optional[Dict] = None
    ) -> bool:
        """
        Process an audio file with mastering.
        
        Args:
            input_path: Path to input audio file
            output_path: Path to save mastered audio
            genre: Genre for preset selection
            custom_params: Custom mastering parameters
            
        Returns:
            True if successful, False otherwise
        """
        try:
            # Load audio
            audio, sr = librosa.load(input_path, sr=self.sample_rate)
            
            # Apply mastering
            mastered_audio = self.master_audio(
                audio, 
                genre=genre, 
                custom_params=custom_params
            )
            
            # Save mastered audio
            sf.write(output_path, mastered_audio, self.sample_rate)
            
            return True
        except Exception as e:
            print(f"Error mastering file {input_path}: {e}")
            return False



