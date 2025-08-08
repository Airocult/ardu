@echo off
echo Starting Arduino Code Editor Backend with debug logging...
cd %~dp0\backend

REM Install required dependencies
python -m pip install -r requirements.txt

REM Set environment variable for more verbose logging
set PYTHONUNBUFFERED=1

REM Start the FastAPI server with uvicorn in debug mode
python -m uvicorn server:app --host 0.0.0.0 --port 8000 --reload --log-level debug