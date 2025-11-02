@echo off
echo.
echo ========================================
echo   Smart Crop Disease Detection App
echo ========================================
echo.
echo Checking for Python...
echo.

cd /d "%~dp0"

REM Try to find Python
python --version >nul 2>&1
if %errorlevel% == 0 (
    echo Python found! Starting setup...
    echo.
    powershell.exe -ExecutionPolicy Bypass -File "%~dp0setup_and_run.ps1"
    goto :end
)

py --version >nul 2>&1
if %errorlevel% == 0 (
    echo Python found! Starting setup...
    echo.
    powershell.exe -ExecutionPolicy Bypass -File "%~dp0setup_and_run.ps1"
    goto :end
)

python3 --version >nul 2>&1
if %errorlevel% == 0 (
    echo Python found! Starting setup...
    echo.
    powershell.exe -ExecutionPolicy Bypass -File "%~dp0setup_and_run.ps1"
    goto :end
)

echo ERROR: Python not found!
echo.
echo Opening Python download page...
start https://www.python.org/downloads/
echo.
echo Please install Python and make sure to check "Add Python to PATH"
echo.
echo After installing:
echo 1. Close this window
echo 2. Double-click RUN_NOW.bat again
echo.
pause

:end

