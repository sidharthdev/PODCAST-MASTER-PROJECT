@echo off
set APP_MODE=dev
call conda activate podcast-mastering
python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000