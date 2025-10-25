"""
True crime podcast mastering preset.

Optimized for dramatic storytelling with clear dialogue
and atmospheric sound design.
"""

from .base import BasePreset


class TrueCrimePreset(BasePreset):
    """Mastering preset optimized for true crime podcasts."""
    
    def __init__(self):
        """Initialize true crime preset."""
        super().__init__()
        
        # Override with true crime specific parameters
        self.parameters = {
            'eq': {
                'highpass_freq': 60.0,  # Deeper low-end for atmosphere
                'lowpass_freq': 12000.0,  # Slightly rolled off highs
                'bands': [
                    (150, 2, 1.0),    # Boost low-mid for warmth
                    (800, 1, 1.0),     # Slight mid boost for clarity
                    (2500, 2, 1.0),    # Boost presence for dialogue
                    (5000, 1, 1.0),    # Slight high-mid boost
                    (8000, -1, 1.0)   # Slight high roll-off
                ]
            },
            'compression': {
                'threshold': -10.0,    # More aggressive compression
                'ratio': 4.0,          # Higher ratio for consistency
                'attack': 0.005,       # Slightly slower attack
                'release': 0.15        # Longer release for smoothness
            },
            'limiting': {
                'ceiling': -0.2        # More headroom for dynamics
            },
            'loudness': {
                'target_lufs': -14.0   # Slightly louder for engagement
            }
        }



