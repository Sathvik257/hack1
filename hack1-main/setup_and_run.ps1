# Comprehensive setup and run script
param(
    [switch]$SkipPythonCheck,
    [switch]$InstallDepsOnly,
    [switch]$RunOnly
)

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "   Automated Setup & Run Script" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# Change to script directory
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptDir

# Find Python
$pythonCmd = $null
if (-not $RunOnly) {
    $pythonPaths = @(
        "python",
        "python3",
        "py"
    )
    
    # Try direct commands first
    foreach ($cmd in $pythonPaths) {
        try {
            $null = & $cmd --version 2>&1
            if ($LASTEXITCODE -eq 0) {
                $pythonCmd = $cmd
                break
            }
        } catch {
            continue
        }
    }
    
    # Try common installation paths
    if (-not $pythonCmd) {
        $searchPaths = @(
            "$env:LOCALAPPDATA\Programs\Python\Python*\python.exe",
            "C:\Program Files\Python*\python.exe",
            "C:\Python*\python.exe",
            "$env:USERPROFILE\AppData\Local\Programs\Python\Python*\python.exe"
        )
        
        foreach ($pattern in $searchPaths) {
            $found = Get-ChildItem -Path $pattern -ErrorAction SilentlyContinue | Select-Object -First 1
            if ($found) {
                $pythonCmd = $found.FullName
                break
            }
        }
    }
    
    if (-not $pythonCmd -and -not $SkipPythonCheck) {
        Write-Host "ERROR: Python not found!" -ForegroundColor Red
        Write-Host "`nPython 3.8+ is required. Please install it from:" -ForegroundColor Yellow
        Write-Host "https://www.python.org/downloads/" -ForegroundColor Cyan
        Write-Host "`nAfter installing Python:" -ForegroundColor Yellow
        Write-Host "1. Restart your terminal/command prompt" -ForegroundColor White
        Write-Host "2. Run this script again: .\setup_and_run.ps1`n" -ForegroundColor White
        
        # Try to open Python download page
        Write-Host "Opening Python download page..." -ForegroundColor Cyan
        Start-Process "https://www.python.org/downloads/"
        
        Write-Host "`nPress any key to exit..." -ForegroundColor Yellow
        $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
        exit 1
    }
    
    if ($pythonCmd) {
        Write-Host "✓ Found Python: $pythonCmd" -ForegroundColor Green
        $version = & $pythonCmd --version 2>&1
        Write-Host "  Version: $version`n" -ForegroundColor Green
    }
}

# Install dependencies
if (-not $RunOnly -and $pythonCmd) {
    Write-Host "Checking dependencies..." -ForegroundColor Cyan
    try {
        & $pythonCmd -c "import flask, tensorflow, numpy, PIL" 2>&1 | Out-Null
        if ($LASTEXITCODE -eq 0) {
            Write-Host "✓ All dependencies are installed!`n" -ForegroundColor Green
        } else {
            throw "Missing dependencies"
        }
    } catch {
        Write-Host "Installing dependencies..." -ForegroundColor Yellow
        Write-Host "This may take 10-15 minutes (especially TensorFlow)...`n" -ForegroundColor Yellow
        
        # Upgrade pip first
        Write-Host "Upgrading pip..." -ForegroundColor Cyan
        & $pythonCmd -m pip install --upgrade pip --quiet
        
        # Install requirements
        Write-Host "Installing packages from requirements.txt..." -ForegroundColor Cyan
        & $pythonCmd -m pip install -r requirements.txt
        
        if ($LASTEXITCODE -ne 0) {
            Write-Host "`nERROR: Failed to install dependencies!" -ForegroundColor Red
            Write-Host "Try running manually: $pythonCmd -m pip install -r requirements.txt`n" -ForegroundColor Yellow
            exit 1
        }
        
        Write-Host "`n✓ Dependencies installed successfully!`n" -ForegroundColor Green
    }
    
    if ($InstallDepsOnly) {
        Write-Host "Dependencies installed. Exiting." -ForegroundColor Green
        exit 0
    }
}

# Check for model
if ($pythonCmd) {
    $modelPath = "models\crop_disease_model.h5"
    $quickModelPath = "models\crop_disease_model_quick.h5"
    
    if ((Test-Path $modelPath) -or (Test-Path $quickModelPath)) {
        Write-Host "✓ Model found!`n" -ForegroundColor Green
    } else {
        Write-Host "⚠ WARNING: No trained model found!" -ForegroundColor Yellow
        Write-Host "  The app will start, but predictions won't work." -ForegroundColor Yellow
        Write-Host "  To train a model, run: $pythonCmd train_model.py`n" -ForegroundColor Yellow
    }
}

# Run the app
if ($pythonCmd) {
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host "   Starting Flask Web Server" -ForegroundColor Cyan
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host "`nServer URL: http://localhost:5001" -ForegroundColor Green
    Write-Host "Press Ctrl+C to stop the server`n" -ForegroundColor Yellow
    Write-Host "========================================`n" -ForegroundColor Cyan
    
    try {
        & $pythonCmd app.py
    } catch {
        Write-Host "`nERROR: Failed to start server: $_" -ForegroundColor Red
        Write-Host "`nPress any key to exit..." -ForegroundColor Yellow
        $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
        exit 1
    }
} else {
    Write-Host "ERROR: Cannot run app without Python!" -ForegroundColor Red
    exit 1
}

