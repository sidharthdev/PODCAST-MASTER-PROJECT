#!/usr/bin/env python3
"""
Training script for genre classification model.

This script provides a command-line interface for training
the genre classification model on labeled audio data.
"""

import argparse
import sys
import os
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from ml_models.genre_classifier.train import GenreClassifier, main


def setup_training_data():
    """Set up example training data structure."""
    data_dir = Path("training_data")
    data_dir.mkdir(exist_ok=True)
    
    # Create genre directories
    genres = ['true_crime', 'comedy', 'business', 'general']
    for genre in genres:
        genre_dir = data_dir / genre
        genre_dir.mkdir(exist_ok=True)
        
        # Create a README for each genre
        readme_path = genre_dir / "README.md"
        with open(readme_path, 'w') as f:
            f.write(f"# {genre.title()} Training Data\n\n")
            f.write(f"Place audio files for {genre} genre in this directory.\n")
            f.write("Supported formats: WAV, MP3, FLAC\n")
            f.write("Recommended: 30-60 seconds per file\n")
    
    print(f"Training data structure created at {data_dir}")
    print("Please add audio files to the appropriate genre directories.")


def main_cli():
    """Main CLI function."""
    parser = argparse.ArgumentParser(
        description="Train genre classification model for podcast mastering"
    )
    parser.add_argument(
        "--setup-data",
        action="store_true",
        help="Set up training data directory structure"
    )
    parser.add_argument(
        "--data-dir",
        type=str,
        default="training_data",
        help="Directory containing genre-labeled audio files"
    )
    parser.add_argument(
        "--model-path",
        type=str,
        default="ml_models/genre_classifier/model.pkl",
        help="Path to save trained model"
    )
    parser.add_argument(
        "--test-audio",
        type=str,
        help="Path to test audio file for prediction"
    )
    
    args = parser.parse_args()
    
    if args.setup_data:
        setup_training_data()
        return
    
    # Check if data directory exists
    if not os.path.exists(args.data_dir):
        print(f"Error: Data directory {args.data_dir} does not exist.")
        print("Use --setup-data to create the directory structure.")
        return
    
    # Check if data directory has genre subdirectories
    data_path = Path(args.data_dir)
    genres = ['true_crime', 'comedy', 'business', 'general']
    missing_genres = []
    
    for genre in genres:
        genre_dir = data_path / genre
        if not genre_dir.exists():
            missing_genres.append(genre)
    
    if missing_genres:
        print(f"Warning: Missing genre directories: {missing_genres}")
        print("Some genres may not be available for training.")
    
    # Create model directory if it doesn't exist
    model_path = Path(args.model_path)
    model_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Run training
    sys.argv = [
        "train_model.py",
        "--data_dir", args.data_dir,
        "--model_path", args.model_path
    ]
    
    if args.test_audio:
        sys.argv.extend(["--test_audio", args.test_audio])
    
    main()


if __name__ == "__main__":
    main_cli()



