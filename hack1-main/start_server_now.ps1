# Quick server starter - checks deps and starts server
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptDir

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "   Starting Flask Server" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# Check if dependencies are installed
Write-Host "Checking dependencies..." -ForegroundColor Cyan
$depsOk = $true

try {
    python -c "import flask" 2>&1 | Out-Null
    Write-Host "✓ Flask installed" -ForegroundColor Green
} catch {
    Write-Host "✗ Flask not installed" -ForegroundColor Red
    $depsOk = $false
}

try {
    python -c "import tensorflow" 2>&1 | Out-Null
    Write-Host "✓ TensorFlow installed" -ForegroundColor Green
} catch {
    Write-Host "✗ TensorFlow not installed (installing now)..." -ForegroundColor Yellow
    $depsOk = $false
}

if (-not $depsOk) {
    Write-Host "`nInstalling missing dependencies..." -ForegroundColor Yellow
    Write-Host "This may take 10-15 minutes. Please wait...`n" -ForegroundColor Yellow
    python -m pip install -r requirements.txt
}

Write-Host "`nStarting Flask server..." -ForegroundColor Cyan
Write-Host "Server will be available at: http://localhost:5001" -ForegroundColor Green
Write-Host "Press Ctrl+C to stop the server`n" -ForegroundColor Yellow
Write-Host "========================================`n" -ForegroundColor Cyan

# Create models directory if it doesn't exist
New-Item -ItemType Directory -Force -Path "models" | Out-Null

# Start the server
python app.py

