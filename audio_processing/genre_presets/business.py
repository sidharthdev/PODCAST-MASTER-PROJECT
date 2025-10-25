"""
Business podcast mastering preset.

Optimized for professional, clear dialogue with balanced
frequency response for business content.
"""

from .base import BasePreset


class BusinessPreset(BasePreset):
    """Mastering preset optimized for business podcasts."""
    
    def __init__(self):
        """Initialize business preset."""
        super().__init__()
        
        # Override with business specific parameters
        self.parameters = {
            'eq': {
                'highpass_freq': 80.0,   # Standard low-end
                'lowpass_freq': 14000.0,  # Slightly rolled off highs
                'bands': [
                    (200, 0, 1.0),     # Neutral low-mid
                    (1000, 1, 1.0),     # Slight mid boost for clarity
                    (2500, 2, 1.0),     # Boost presence for speech
                    (5000, 1, 1.0),     # Slight high-mid boost
                    (8000, 0, 1.0)      # Neutral highs
                ]
            },
            'compression': {
                'threshold': -12.0,    # Moderate compression
                'ratio': 3.5,          # Balanced ratio
                'attack': 0.003,       # Standard attack
                'release': 0.12        # Standard release
            },
            'limiting': {
                'ceiling': -0.1        # Standard limiting
            },
            'loudness': {
                'target_lufs': -16.0   # Standard loudness
            }
        }



