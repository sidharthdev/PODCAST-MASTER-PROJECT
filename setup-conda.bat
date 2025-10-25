@echo off
REM Setup script for podcast mastering conda environment (Windows)

echo 🎵 Setting up Podcast Mastering Environment...

REM Check if conda is installed
where conda >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Conda is not installed. Please install Miniconda or Anaconda first.
    echo    Download from: https://docs.conda.io/en/latest/miniconda.html
    pause
    exit /b 1
)

REM Create conda environment
echo 📦 Creating conda environment...
conda env create -f environment.yml

REM Activate environment
echo 🔄 Activating environment...
call conda activate podcast-mastering

REM Verify installation
echo ✅ Verifying installation...
python -c "import librosa, soundfile, torch, fastapi; print('All dependencies installed successfully!')"

REM Create necessary directories
echo 📁 Creating directories...
if not exist uploads mkdir uploads
if not exist processed mkdir processed
if not exist temp mkdir temp
if not exist logs mkdir logs
if not exist data\training\audio mkdir data\training\audio
if not exist data\samples mkdir data\samples
if not exist data\models mkdir data\models
if not exist data\exports mkdir data\exports
if not exist assets\images mkdir assets\images
if not exist assets\audio mkdir assets\audio
if not exist assets\documents mkdir assets\documents
if not exist assets\templates mkdir assets\templates

REM Set up environment file
echo ⚙️ Setting up environment configuration...
if not exist .env (
    copy env.example .env
    echo 📝 Created .env file from template. Please edit with your API keys.
)

echo 🎉 Setup complete!
echo.
echo To activate the environment, run:
echo   conda activate podcast-mastering
echo.
echo To start the API server:
echo   uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
echo.
echo To start the frontend:
echo   cd frontend ^&^& npm install ^&^& npm run dev
pause



