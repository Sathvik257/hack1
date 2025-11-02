# Script that waits for Python installation and then runs everything
Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "   Waiting for Python Installation" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptDir

Write-Host "This script will check for Python every 5 seconds." -ForegroundColor Yellow
Write-Host "Install Python and this script will automatically detect it.`n" -ForegroundColor Yellow

# Open Python download if not already open
$pythonPage = Get-Process | Where-Object { $_.MainWindowTitle -like "*python.org*" }
if (-not $pythonPage) {
    Write-Host "Opening Python download page..." -ForegroundColor Cyan
    Start-Process "https://www.python.org/downloads/"
}

Write-Host "Download Python from the browser window." -ForegroundColor Green
Write-Host "Make sure to check 'Add Python to PATH' during installation!`n" -ForegroundColor Yellow

$pythonCmd = $null
$attempts = 0
$maxAttempts = 60  # Check for 5 minutes (60 * 5 seconds)

Write-Host "Checking for Python..." -ForegroundColor Cyan

while ($attempts -lt $maxAttempts) {
    $attempts++
    
    # Try to find Python
    $pythonPaths = @("python", "py", "python3")
    foreach ($cmd in $pythonPaths) {
        try {
            $version = & $cmd --version 2>&1
            if ($LASTEXITCODE -eq 0 -or $version -like "Python *") {
                $pythonCmd = $cmd
                Write-Host "`n✓ Python detected! Version: $version" -ForegroundColor Green
                break
            }
        } catch {
            continue
        }
    }
    
    if ($pythonCmd) {
        break
    }
    
    # Show progress every 30 seconds
    if ($attempts % 6 -eq 0) {
        $seconds = $attempts * 5
        Write-Host "Still waiting... ($seconds seconds)" -ForegroundColor Gray
    } else {
        Write-Host "." -NoNewline -ForegroundColor Gray
    }
    
    Start-Sleep -Seconds 5
}

if (-not $pythonCmd) {
    Write-Host "`n`nPython not detected after 5 minutes." -ForegroundColor Red
    Write-Host "Please:" -ForegroundColor Yellow
    Write-Host "1. Make sure Python is installed" -ForegroundColor White
    Write-Host "2. Check 'Add Python to PATH' during installation" -ForegroundColor White
    Write-Host "3. Close and reopen PowerShell" -ForegroundColor White
    Write-Host "4. Run: .\setup_and_run.ps1`n" -ForegroundColor White
    pause
    exit 1
}

Write-Host "`nPython found! Continuing with setup...`n" -ForegroundColor Green

# Now run the full setup
Write-Host "Installing dependencies (this takes 10-15 minutes)..." -ForegroundColor Yellow
Write-Host "Please be patient, especially for TensorFlow...`n" -ForegroundColor Yellow

try {
    # Upgrade pip
    & $pythonCmd -m pip install --upgrade pip --quiet
    
    # Install requirements
    & $pythonCmd -m pip install -r requirements.txt
    
    if ($LASTEXITCODE -ne 0) {
        Write-Host "`nERROR: Failed to install dependencies" -ForegroundColor Red
        Write-Host "Try manually: $pythonCmd -m pip install -r requirements.txt" -ForegroundColor Yellow
        pause
        exit 1
    }
    
    Write-Host "`n✓ Dependencies installed!`n" -ForegroundColor Green
    
    # Check for model
    $modelPath = "models\crop_disease_model.h5"
    $quickModelPath = "models\crop_disease_model_quick.h5"
    
    if ((Test-Path $modelPath) -or (Test-Path $quickModelPath)) {
        Write-Host "✓ Model found!`n" -ForegroundColor Green
    } else {
        Write-Host "⚠ WARNING: No model found. Predictions won't work." -ForegroundColor Yellow
        Write-Host "  Train a model with: $pythonCmd train_model.py`n" -ForegroundColor Yellow
    }
    
    # Start the server
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host "   Starting Flask Web Server" -ForegroundColor Cyan
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host "`nServer URL: http://localhost:5001" -ForegroundColor Green
    Write-Host "Press Ctrl+C to stop the server`n" -ForegroundColor Yellow
    Write-Host "========================================`n" -ForegroundColor Cyan
    
    & $pythonCmd app.py
    
} catch {
    Write-Host "`nERROR: $($_.Exception.Message)" -ForegroundColor Red
    pause
    exit 1
}

