#!/bin/bash
# Setup script for podcast mastering conda environment

echo "🎵 Setting up Podcast Mastering Environment..."

# Check if conda is installed
if ! command -v conda &> /dev/null; then
    echo "❌ Conda is not installed. Please install Miniconda or Anaconda first."
    echo "   Download from: https://docs.conda.io/en/latest/miniconda.html"
    exit 1
fi

# Create conda environment
echo "📦 Creating conda environment..."
conda env create -f environment.yml

# Activate environment
echo "🔄 Activating environment..."
conda activate podcast-mastering

# Verify installation
echo "✅ Verifying installation..."
python -c "import librosa, soundfile, torch, fastapi; print('All dependencies installed successfully!')"

# Create necessary directories
echo "📁 Creating directories..."
mkdir -p uploads processed temp logs
mkdir -p data/training/audio data/samples data/models data/exports
mkdir -p assets/images assets/audio assets/documents assets/templates

# Set up environment file
echo "⚙️ Setting up environment configuration..."
if [ ! -f .env ]; then
    cp env.example .env
    echo "📝 Created .env file from template. Please edit with your API keys."
fi

echo "🎉 Setup complete!"
echo ""
echo "To activate the environment, run:"
echo "  conda activate podcast-mastering"
echo ""
echo "To start the API server:"
echo "  uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000"
echo ""
echo "To start the frontend:"
echo "  cd frontend && npm install && npm run dev"



