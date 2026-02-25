@echo off
REM Portfolio Tracker - Windows Setup Script

echo.
echo ========================================
echo   Portfolio Tracker Installation
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo [OK] Python is installed

REM Create virtual environment
echo.
echo Creating virtual environment...
python -m venv venv

if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)

echo [OK] Virtual environment created

REM Activate virtual environment
echo.
echo Activating virtual environment...
call venv\Scripts\activate.bat

if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)

echo [OK] Virtual environment activated

REM Upgrade pip
echo.
echo Upgrading pip...
python -m pip install --upgrade pip >nul 2>&1

REM Install dependencies
echo.
echo Installing dependencies (this may take a minute)...
pip install -r requirements.txt

if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo [OK] Dependencies installed successfully

echo.
echo ========================================
echo   Installation Complete!
echo ========================================
echo.
echo To run the application:
echo   1. Run: venv\Scripts\activate.bat
echo   2. Run: python main.py
echo.
echo For demo mode:
echo   python main.py --demo
echo.
echo For quick examples:
echo   python quick_start.py
echo.
pause
