@echo off
chcp 65001 >nul
echo ================================================================================
echo 🚀 Running Pipeline Script
echo ================================================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in the PATH
    echo 📥 Download Python from: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✅ Python detected
echo.

REM Check and install dependencies
echo 🔍 Checking dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ❌ Error installing dependencies
    pause
    exit /b 1
)
echo ✅ Dependencies are up to date.
echo.

REM Run the script
echo 🚀 Launching the script...
echo.
python Scripts\pipeline.py

echo.
echo ================================================================================
echo 🎉 Done!
echo ================================================================================
pause
