@echo off
REM Mjolnir Framework Setup Script - Windows

echo === Mjolnir Framework Setup ===
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed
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

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

REM Check for .env file
if not exist .env (
    echo.
    echo Warning: .env file not found
    echo Copying .env.template to .env
    copy .env.template .env
    echo Please configure .env file with your settings
)

REM Test connections
echo.
echo Testing connections...
python -c "from config.db_config import test_connection as test_db; from config.api_config import test_connection as test_api; print('Testing database connection...'); print('✓ Database connection successful' if test_db() else '✗ Database connection failed'); print('Testing API connection...'); print('✓ API connection successful' if test_api() else '✗ API connection failed')" 2>nul || echo Connection tests skipped - configure .env first

echo.
echo === Setup Complete ===
echo.
echo To activate the virtual environment, run:
echo   venv\Scripts\activate.bat
echo.
echo To run tests:
echo   pytest tests/
echo.

pause

:: ---
:: Update log:
:: - 2026-02-26 22:18
