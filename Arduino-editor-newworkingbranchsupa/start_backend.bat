@echo off
echo Starting Arduino Code Editor Backend...
cd %~dp0\backend

REM Install required dependencies
python -m pip install -r requirements.txt

REM Start the FastAPI server with uvicorn
python -m uvicorn server:app --host 0.0.0.0 --port 8000 --reload