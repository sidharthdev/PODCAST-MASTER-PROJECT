"""
Audio processing service.

This module provides business logic for audio processing,
integrating with the audio_processing module.
"""

import asyncio
from pathlib import Path
from typing import Dict, Optional
import uuid
from datetime import datetime

from audio_processing import NoiseReducer, AudioMaster, AudioUtils


from ..schemas.audio import AudioAnalysis


class AudioService:
    """Service for audio processing operations."""
    
    def __init__(self):
        """Initialize audio service."""
        self.noise_reducer = NoiseReducer()
        self.audio_master = AudioMaster()
        self.audio_utils = AudioUtils()
    
    async def process_audio(
        self,
        file_path: str,
        genre: str = "general",
        noise_reduction: bool = True,
        custom_params: Optional[Dict] = None
    ) -> str:
        """
        Process audio file with mastering and noise reduction.
        
        Args:
            file_path: Path to input audio file
            genre: Genre for mastering preset
            noise_reduction: Whether to apply noise reduction
            custom_params: Custom mastering parameters
            
        Returns:
            Path to processed audio file
        """
        try:
            # Load audio
            audio, sample_rate = self.audio_utils.load_audio(file_path)
            
            # Apply noise reduction if requested
            if noise_reduction:
                audio = self.noise_reducer.reduce_noise(audio)
            
            # Apply mastering
            mastered_audio = self.audio_master.master_audio(
                audio, 
                genre=genre, 
                custom_params=custom_params
            )
            
            # Generate output path
            input_path = Path(file_path)
            output_filename = f"{input_path.stem}_mastered{input_path.suffix}"
            output_path = Path("processed") / output_filename
            
            # Save processed audio
            self.audio_utils.save_audio(
                mastered_audio, 
                str(output_path), 
                sample_rate
            )
            
            return str(output_path)
            
        except Exception as e:
            raise Exception(f"Audio processing failed: {str(e)}")
    
    async def analyze_audio(self, file_path: str) -> AudioAnalysis:
        """
        Analyze audio file characteristics.
        
        Args:
            file_path: Path to audio file
            
        Returns:
            Audio analysis results
        """
        try:
            # Load audio
            audio, sample_rate = self.audio_utils.load_audio(file_path)
            
            # Get audio info
            audio_info = self.audio_utils.get_audio_info(file_path)
            
            # Analyze audio characteristics
            analysis_data = self.audio_utils.analyze_audio(audio, sample_rate)
            
            # Detect silence segments
            silence_segments = self.audio_utils.detect_silence(audio)
            silence_data = [
                {"start": start, "end": end} 
                for start, end in silence_segments
            ]
            
            # Create analysis response
            analysis = AudioAnalysis(
                file_id=str(uuid.uuid4()),
                duration=audio_info['duration'],
                sample_rate=audio_info['sample_rate'],
                channels=audio_info['channels'],
                rms=analysis_data['rms'],
                peak=analysis_data['peak'],
                peak_db=analysis_data['peak_db'],
                rms_db=analysis_data['rms_db'],
                spectral_centroid=analysis_data['spectral_centroid_mean'],
                zero_crossing_rate=analysis_data['zero_crossing_rate_mean'],
                mfcc_features=analysis_data['mfcc_mean'],
                silence_segments=silence_data
            )
            
            return analysis
            
        except Exception as e:
            raise Exception(f"Audio analysis failed: {str(e)}")
    
    async def batch_process(
        self,
        file_paths: list,
        genre: str = "general",
        noise_reduction: bool = True
    ) -> Dict[str, str]:
        """
        Process multiple audio files in batch.
        
        Args:
            file_paths: List of input file paths
            genre: Genre for mastering preset
            noise_reduction: Whether to apply noise reduction
            
        Returns:
            Dictionary mapping input paths to output paths
        """
        results = {}
        
        # Process files concurrently
        tasks = []
        for file_path in file_paths:
            task = self.process_audio(
                file_path=file_path,
                genre=genre,
                noise_reduction=noise_reduction
            )
            tasks.append(task)
        
        # Wait for all tasks to complete
        output_paths = await asyncio.gather(*tasks, return_exceptions=True)
        
        # Map results
        for i, (input_path, output_path) in enumerate(zip(file_paths, output_paths)):
            if isinstance(output_path, Exception):
                results[input_path] = f"Error: {str(output_path)}"
            else:
                results[input_path] = output_path
        
        return results
    
    def get_available_genres(self) -> list:
        """
        Get list of available mastering genres.
        
        Returns:
            List of available genres
        """
        from ...audio_processing.genre_presets import GenrePresets
        presets = GenrePresets()
        return presets.list_genres()
    
    def get_genre_preset(self, genre: str) -> Dict:
        """
        Get mastering parameters for a specific genre.
        
        Args:
            genre: Genre name
            
        Returns:
            Dictionary of mastering parameters
        """
        from ...audio_processing.genre_presets import GenrePresets
        presets = GenrePresets()
        return presets.get_preset(genre)



