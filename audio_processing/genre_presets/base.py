"""
Base preset class for genre-specific mastering parameters.
"""

from typing import Dict


class BasePreset:
    """Base class for genre-specific mastering presets."""
    
    def __init__(self):
        """Initialize base preset with general parameters."""
        self.parameters = {
            'eq': {
                'highpass_freq': 80.0,
                'lowpass_freq': 15000.0,
                'bands': [
                    (200, 0, 1.0),    # Low-mid presence
                    (1000, 0, 1.0),   # Mid clarity
                    (3000, 0, 1.0),   # High-mid presence
                    (8000, 0, 1.0)    # High clarity
                ]
            },
            'compression': {
                'threshold': -12.0,
                'ratio': 3.0,
                'attack': 0.003,
                'release': 0.1
            },
            'limiting': {
                'ceiling': -0.1
            },
            'loudness': {
                'target_lufs': -16.0
            }
        }
    
    def get_parameters(self) -> Dict:
        """
        Get mastering parameters.
        
        Returns:
            Dictionary of mastering parameters
        """
        return self.parameters
    
    def get_eq_bands(self) -> list:
        """
        Get EQ band parameters.
        
        Returns:
            List of (frequency, gain, Q) tuples
        """
        return self.parameters['eq']['bands']
    
    def get_compression_params(self) -> Dict:
        """
        Get compression parameters.
        
        Returns:
            Dictionary of compression parameters
        """
        return self.parameters['compression']
    
    def get_limiting_params(self) -> Dict:
        """
        Get limiting parameters.
        
        Returns:
            Dictionary of limiting parameters
        """
        return self.parameters['limiting']
    
    def get_loudness_params(self) -> Dict:
        """
        Get loudness parameters.
        
        Returns:
            Dictionary of loudness parameters
        """
        return self.parameters['loudness']



