"""
Genre-specific mastering presets for podcast audio.

This module provides genre-specific EQ, compression, and mastering
parameters optimized for different podcast types.
"""

from .true_crime import TrueCrimePreset
from .comedy import ComedyPreset
from .business import BusinessPreset
from .base import BasePreset


class GenrePresets:
    """Manager for genre-specific mastering presets."""
    
    def __init__(self):
        """Initialize genre presets."""
        self.presets = {
            'true_crime': TrueCrimePreset(),
            'comedy': ComedyPreset(),
            'business': BusinessPreset(),
            'general': BasePreset()
        }
    
    def get_preset(self, genre: str) -> dict:
        """
        Get mastering parameters for a specific genre.
        
        Args:
            genre: Genre name
            
        Returns:
            Dictionary of mastering parameters
        """
        if genre in self.presets:
            return self.presets[genre].get_parameters()
        else:
            return self.presets['general'].get_parameters()
    
    def list_genres(self) -> list[str]:
        """
        Get list of available genres.
        
        Returns:
            List of genre names
        """
        return list(self.presets.keys())


__all__ = ['GenrePresets', 'TrueCrimePreset', 'ComedyPreset', 'BusinessPreset', 'BasePreset']



