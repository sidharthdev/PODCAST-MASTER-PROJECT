"""
Comedy podcast mastering preset.

Optimized for energetic, punchy sound with clear dialogue
and dynamic range for comedic timing.
"""

from .base import BasePreset


class ComedyPreset(BasePreset):
    """Mastering preset optimized for comedy podcasts."""
    
    def __init__(self):
        """Initialize comedy preset."""
        super().__init__()
        
        # Override with comedy specific parameters
        self.parameters = {
            'eq': {
                'highpass_freq': 100.0,  # Tighter low-end
                'lowpass_freq': 16000.0,  # Extended highs for energy
                'bands': [
                    (200, 0, 1.0),     # Neutral low-mid
                    (1000, 1, 1.0),     # Slight mid boost
                    (3000, 2, 1.0),     # Boost presence for punch
                    (6000, 1, 1.0),     # Slight high-mid boost
                    (10000, 1, 1.0)     # High sparkle
                ]
            },
            'compression': {
                'threshold': -8.0,     # More aggressive for punch
                'ratio': 5.0,          # Higher ratio for energy
                'attack': 0.002,       # Fast attack for punch
                'release': 0.08        # Medium release
            },
            'limiting': {
                'ceiling': -0.1        # Standard limiting
            },
            'loudness': {
                'target_lufs': -15.0   # Slightly louder for energy
            }
        }



