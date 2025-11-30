@echo off
REM ---------------------------
REM Humanity Community Agent Startup Script
REM ---------------------------

REM 1. Check Python version
python --version >nul 2>&1
IF %ERRORLEVEL% NEQ 0 (
    echo Python not found. Please install Python 3.x and add it to PATH.
    pause
    exit /b
)

REM 2. Install dependencies
echo Installing dependencies...
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

REM 3. Start FastAPI server
echo Starting FastAPI server...
uvicorn app:app --reload

pause
