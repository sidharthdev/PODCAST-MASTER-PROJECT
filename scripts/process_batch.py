#!/usr/bin/env python3
"""
Batch processing script for podcast mastering.

This script processes multiple audio files in batch,
applying noise reduction and mastering to entire directories.
"""

import argparse
import sys
import os
from pathlib import Path
import asyncio
from typing import List

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from audio_processing import NoiseReducer, AudioMaster, AudioUtils
from backend.services.audio_service import AudioService


class BatchProcessor:
    """Batch processor for audio files."""
    
    def __init__(self, output_dir: str = "processed_batch"):
        """
        Initialize batch processor.
        
        Args:
            output_dir: Directory for processed files
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        self.noise_reducer = NoiseReducer()
        self.audio_master = AudioMaster()
        self.audio_utils = AudioUtils()
    
    def process_single_file(
        self,
        input_path: str,
        genre: str = "general",
        noise_reduction: bool = True,
        custom_params: dict = None
    ) -> str:
        """
        Process a single audio file.
        
        Args:
            input_path: Path to input audio file
            genre: Genre for mastering preset
            noise_reduction: Whether to apply noise reduction
            custom_params: Custom mastering parameters
            
        Returns:
            Path to processed audio file
        """
        try:
            # Load audio
            audio, sample_rate = self.audio_utils.load_audio(input_path)
            
            # Apply noise reduction if requested
            if noise_reduction:
                audio = self.noise_reducer.reduce_noise(audio)
            
            # Apply mastering
            mastered_audio = self.audio_master.master_audio(
                audio,
                genre=genre,
                custom_params=custom_params
            )
            
            # Generate output filename
            input_path_obj = Path(input_path)
            output_filename = f"{input_path_obj.stem}_mastered{input_path_obj.suffix}"
            output_path = self.output_dir / output_filename
            
            # Save processed audio
            self.audio_utils.save_audio(
                mastered_audio,
                str(output_path),
                sample_rate
            )
            
            return str(output_path)
            
        except Exception as e:
            print(f"Error processing {input_path}: {e}")
            return None
    
    def process_directory(
        self,
        input_dir: str,
        genre: str = "general",
        noise_reduction: bool = True,
        file_extensions: List[str] = None
    ) -> dict:
        """
        Process all audio files in a directory.
        
        Args:
            input_dir: Directory containing audio files
            genre: Genre for mastering preset
            noise_reduction: Whether to apply noise reduction
            file_extensions: List of file extensions to process
            
        Returns:
            Dictionary mapping input paths to output paths
        """
        if file_extensions is None:
            file_extensions = ['.wav', '.mp3', '.flac', '.aiff', '.m4a']
        
        input_path = Path(input_dir)
        if not input_path.exists():
            raise ValueError(f"Input directory {input_dir} does not exist")
        
        # Find all audio files
        audio_files = []
        for ext in file_extensions:
            audio_files.extend(input_path.glob(f"*{ext}"))
            audio_files.extend(input_path.glob(f"*{ext.upper()}"))
        
        if not audio_files:
            print(f"No audio files found in {input_dir}")
            return {}
        
        print(f"Found {len(audio_files)} audio files to process")
        
        # Process files
        results = {}
        for i, audio_file in enumerate(audio_files, 1):
            print(f"Processing {i}/{len(audio_files)}: {audio_file.name}")
            
            output_path = self.process_single_file(
                str(audio_file),
                genre=genre,
                noise_reduction=noise_reduction
            )
            
            if output_path:
                results[str(audio_file)] = output_path
                print(f"  -> {output_path}")
            else:
                print(f"  -> Failed")
        
        return results
    
    def process_file_list(
        self,
        file_list: List[str],
        genre: str = "general",
        noise_reduction: bool = True
    ) -> dict:
        """
        Process a list of audio files.
        
        Args:
            file_list: List of audio file paths
            genre: Genre for mastering preset
            noise_reduction: Whether to apply noise reduction
            
        Returns:
            Dictionary mapping input paths to output paths
        """
        results = {}
        
        for i, file_path in enumerate(file_list, 1):
            print(f"Processing {i}/{len(file_list)}: {file_path}")
            
            if not os.path.exists(file_path):
                print(f"  -> File not found: {file_path}")
                continue
            
            output_path = self.process_single_file(
                file_path,
                genre=genre,
                noise_reduction=noise_reduction
            )
            
            if output_path:
                results[file_path] = output_path
                print(f"  -> {output_path}")
            else:
                print(f"  -> Failed")
        
        return results


def main():
    """Main function."""
    parser = argparse.ArgumentParser(
        description="Batch process audio files for podcast mastering"
    )
    parser.add_argument(
        "input_path",
        help="Input directory or file path"
    )
    parser.add_argument(
        "--output-dir",
        default="processed_batch",
        help="Output directory for processed files"
    )
    parser.add_argument(
        "--genre",
        default="general",
        choices=["true_crime", "comedy", "business", "general"],
        help="Genre preset for mastering"
    )
    parser.add_argument(
        "--no-noise-reduction",
        action="store_true",
        help="Skip noise reduction"
    )
    parser.add_argument(
        "--extensions",
        nargs="+",
        default=[".wav", ".mp3", ".flac", ".aiff", ".m4a"],
        help="File extensions to process"
    )
    parser.add_argument(
        "--file-list",
        help="Text file containing list of audio files to process"
    )
    
    args = parser.parse_args()
    
    # Initialize batch processor
    processor = BatchProcessor(output_dir=args.output_dir)
    
    # Process files
    if args.file_list:
        # Process from file list
        with open(args.file_list, 'r') as f:
            file_list = [line.strip() for line in f if line.strip()]
        
        results = processor.process_file_list(
            file_list,
            genre=args.genre,
            noise_reduction=not args.no_noise_reduction
        )
    elif os.path.isdir(args.input_path):
        # Process directory
        results = processor.process_directory(
            args.input_path,
            genre=args.genre,
            noise_reduction=not args.no_noise_reduction,
            file_extensions=args.extensions
        )
    elif os.path.isfile(args.input_path):
        # Process single file
        results = processor.process_file_list(
            [args.input_path],
            genre=args.genre,
            noise_reduction=not args.no_noise_reduction
        )
    else:
        print(f"Error: {args.input_path} is not a valid file or directory")
        return
    
    # Print summary
    print(f"\nProcessing complete!")
    print(f"Processed: {len(results)} files")
    print(f"Output directory: {args.output_dir}")
    
    # Save results to file
    results_file = Path(args.output_dir) / "processing_results.txt"
    with open(results_file, 'w') as f:
        f.write("Processing Results\n")
        f.write("==================\n\n")
        for input_path, output_path in results.items():
            f.write(f"{input_path} -> {output_path}\n")
    
    print(f"Results saved to: {results_file}")


if __name__ == "__main__":
    main()



