# Data Directory

This directory contains data assets for the podcast mastering application.

## Structure

```
data/
├── training/              # Training data for ML models
│   ├── audio/            # Raw audio files for training
│   ├── features/         # Extracted features
│   └── labels/           # Training labels
├── samples/              # Sample audio files
│   ├── true_crime/       # True crime samples
│   ├── comedy/           # Comedy samples
│   ├── business/         # Business samples
│   └── general/          # General samples
├── models/               # Trained models
│   ├── genre_classifier/
│   └── audio_enhancer/
└── exports/             # Exported data and reports
```

## Usage

- **Training Data**: Place audio files for model training in `training/audio/`
- **Samples**: Add sample audio files for testing in `samples/`
- **Models**: Trained models are stored in `models/`
- **Exports**: Generated reports and exports go in `exports/`

## File Formats

- **Audio**: WAV, MP3, FLAC, AIFF, M4A
- **Features**: JSON, NPZ, CSV
- **Models**: PKL, JOBLIB, PT, ONNX
- **Exports**: JSON, CSV, PDF

## Notes

- This directory is git-ignored to prevent large files from being committed
- Use `.gitkeep` files to maintain directory structure
- Consider using Git LFS for large audio files
- Regular cleanup of temporary files is recommended



