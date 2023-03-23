@echo off
REM Chess Game Setup Script for Windows

echo =========================================
echo Chess Game - Setup Script
echo =========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed.
    echo Please install Python 3.8 or later and try again.
    pause
    exit /b 1
)

echo Python version:
python --version
echo.

REM Create virtual environment
echo Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip

REM Install requirements
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo =========================================
echo Setup complete!
echo =========================================
echo.
echo To run the game:
echo   1. Activate the virtual environment:
echo      venv\Scripts\activate
echo.
echo   2. Run the game:
echo      python main.py
echo.
echo To deactivate the virtual environment:
echo      deactivate
echo.
echo =========================================
pause
