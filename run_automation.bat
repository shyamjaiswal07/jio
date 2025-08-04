@echo off
echo Jio Automation Tool
echo ===================

echo.
echo Choose an option:
echo 1. Run Basic Automation
echo 2. Run Advanced Automation
echo 3. Run Simple Token Extraction
echo 4. Install Dependencies
echo 5. Exit
echo.

set /p choice="Enter your choice (1-5): "

if "%choice%"=="1" (
    echo.
    echo Running Basic Automation...
    python jio_automation.py
    pause
) else if "%choice%"=="2" (
    echo.
    echo Running Advanced Automation...
    python advanced_automation.py
    pause
) else if "%choice%"=="3" (
    echo.
    echo Running Simple Token Extraction...
    python simple_token_extraction.py
    pause
) else if "%choice%"=="4" (
    echo.
    echo Installing Dependencies...
    pip install -r requirements.txt
    echo.
    echo Dependencies installed successfully!
    pause
) else if "%choice%"=="5" (
    echo.
    echo Exiting...
    exit
) else (
    echo.
    echo Invalid choice. Please try again.
    pause
    goto :eof
) 