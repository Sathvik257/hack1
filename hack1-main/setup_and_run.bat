@echo off
echo.
echo ========================================
echo   Smart Crop Disease Detection
echo ========================================
echo.
powershell.exe -ExecutionPolicy Bypass -File "%~dp0setup_and_run.ps1"
if errorlevel 1 (
    echo.
    echo Setup failed. Please check the error messages above.
    pause
)

