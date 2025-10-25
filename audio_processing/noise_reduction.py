"""
Noise reduction module using noisereduce and librosa.

This module provides advanced noise reduction capabilities for podcast audio.
"""

import librosa
import noisereduce as nr
import numpy as np
from typing import Tuple, Optional
import soundfile as sf


class NoiseReducer:
    """Advanced noise reduction for podcast audio."""
    
    def __init__(self, sample_rate: int = 44100):
        """
        Initialize the noise reducer.
        
        Args:
            sample_rate: Target sample rate for processing
        """
        self.sample_rate = sample_rate
    
    def reduce_noise(
        self, 
        audio: np.ndarray, 
        noise_reduction_factor: float = 0.8,
        stationary: bool = True,
        use_tqdm: bool = False
    ) -> np.ndarray:
        """
        Reduce noise from audio using noisereduce.
        
        Args:
            audio: Input audio array
            noise_reduction_factor: Strength of noise reduction (0.0-1.0)
            stationary: Whether noise is stationary
            use_tqdm: Show progress bar
            
        Returns:
            Noise-reduced audio array
        """
        try:
            # Apply noise reduction
            reduced_audio = nr.reduce_noise(
                y=audio,
                sr=self.sample_rate,
                prop_decrease=noise_reduction_factor,
                stationary=stationary,
                use_tqdm=use_tqdm
            )
            return reduced_audio
        except Exception as e:
            print(f"Error in noise reduction: {e}")
            return audio
    
    def spectral_gating(
        self, 
        audio: np.ndarray, 
        threshold: float = -20.0
    ) -> np.ndarray:
        """
        Apply spectral gating for additional noise reduction.
        
        Args:
            audio: Input audio array
            threshold: Noise gate threshold in dB
            
        Returns:
            Processed audio array
        """
        # Convert to dB
        audio_db = librosa.amplitude_to_db(np.abs(audio))
        
        # Apply gate
        gate_mask = audio_db > threshold
        gated_audio = audio * gate_mask
        
        return gated_audio
    
    def adaptive_noise_reduction(
        self, 
        audio: np.ndarray,
        noise_sample_duration: float = 0.5
    ) -> np.ndarray:
        """
        Adaptive noise reduction using noise sample from beginning of audio.
        
        Args:
            audio: Input audio array
            noise_sample_duration: Duration of noise sample in seconds
            
        Returns:
            Noise-reduced audio array
        """
        # Extract noise sample from beginning
        noise_sample_length = int(noise_sample_duration * self.sample_rate)
        noise_sample = audio[:noise_sample_length]
        
        # Apply noise reduction with noise sample
        reduced_audio = nr.reduce_noise(
            y=audio,
            y_noise=noise_sample,
            sr=self.sample_rate,
            prop_decrease=0.8
        )
        
        return reduced_audio
    
    def process_file(
        self, 
        input_path: str, 
        output_path: str,
        noise_reduction_factor: float = 0.8
    ) -> bool:
        """
        Process an audio file with noise reduction.
        
        Args:
            input_path: Path to input audio file
            output_path: Path to save processed audio
            noise_reduction_factor: Strength of noise reduction
            
        Returns:
            True if successful, False otherwise
        """
        try:
            # Load audio
            audio, sr = librosa.load(input_path, sr=self.sample_rate)
            
            # Apply noise reduction
            processed_audio = self.reduce_noise(
                audio, 
                noise_reduction_factor=noise_reduction_factor
            )
            
            # Save processed audio
            sf.write(output_path, processed_audio, self.sample_rate)
            
            return True
        except Exception as e:
            print(f"Error processing file {input_path}: {e}")
            return False



