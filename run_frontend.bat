@echo off
REM Climate Pattern Clustering - Frontend Startup Script
REM Windows Batch Script

setlocal enabledelayedexpansion

echo.
echo ========================================
echo  Climate Pattern Clustering System
echo  Frontend Startup Script
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7+ from python.org
    pause
    exit /b 1
)

REM Get the current directory
set SCRIPT_DIR=%~dp0
cd /d "%SCRIPT_DIR%"

echo [1] Checking virtual environment...
if not exist "venv\Scripts\activate.bat" (
    echo [!] Virtual environment not found
    echo [2] Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
    echo [✓] Virtual environment created
) else (
    echo [✓] Virtual environment found
)

echo.
echo [3] Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)
echo [✓] Virtual environment activated

echo.
echo [4] Installing/updating dependencies...
pip install -q --upgrade pip
pip install -q -r requirements.txt
if errorlevel 1 (
    echo WARNING: Some packages may not have installed correctly
    echo Attempting to continue...
)
echo [✓] Dependencies installed

echo.
echo ========================================
echo  Starting Climate Pattern Clustering
echo  Frontend Server
echo ========================================
echo.
echo [✓] Opening web interface...
echo.
echo The application will start on:
echo   → http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.

timeout /t 2 >nul

REM Start the Flask application
python app.py

pause
