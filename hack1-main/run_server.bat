@echo off
title Flask Server - Crop Disease Detection
echo.
echo ========================================
echo   Starting Flask Server
echo ========================================
echo.
echo Server will be available at: http://localhost:5001
echo.
echo Press Ctrl+C to stop the server
echo.
cd /d "%~dp0"
python app.py
pause

