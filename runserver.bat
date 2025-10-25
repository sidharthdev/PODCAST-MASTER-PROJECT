@echo off
REM Activate the conda environment
call conda activate podcast-mastering

REM Run Uvicorn with the environment's Python
python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000