# Helper script to run the Flask app
Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "   Smart Crop Disease Detection App" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# Try to find Python
$pythonPaths = @(
    "python",
    "python3",
    "py",
    "C:\Python*\python.exe",
    "$env:LOCALAPPDATA\Programs\Python\Python*\python.exe",
    "C:\Program Files\Python*\python.exe",
    "C:\Users\$env:USERNAME\AppData\Local\Programs\Python\Python*\python.exe"
)

$pythonCmd = $null
foreach ($path in $pythonPaths) {
    if ($path -like "*\*") {
        $found = Get-ChildItem -Path $path -ErrorAction SilentlyContinue | Select-Object -First 1
        if ($found) {
            $pythonCmd = $found.FullName
            break
        }
    } else {
        try {
            $version = & $path --version 2>&1
            if ($LASTEXITCODE -eq 0 -or $version -like "Python *") {
                $pythonCmd = $path
                break
            }
        } catch {
            continue
        }
    }
}

if (-not $pythonCmd) {
    Write-Host "ERROR: Python not found!" -ForegroundColor Red
    Write-Host "`nPlease install Python 3.8 or higher from:" -ForegroundColor Yellow
    Write-Host "https://www.python.org/downloads/" -ForegroundColor Yellow
    Write-Host "`nMake sure to check 'Add Python to PATH' during installation.`n" -ForegroundColor Yellow
    pause
    exit 1
}

Write-Host "Found Python: $pythonCmd" -ForegroundColor Green
$version = & $pythonCmd --version 2>&1
Write-Host "Version: $version`n" -ForegroundColor Green

# Change to script directory
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptDir

# Check if requirements are installed
Write-Host "Checking dependencies..." -ForegroundColor Cyan
try {
    & $pythonCmd -c "import flask, tensorflow, numpy, PIL" 2>&1 | Out-Null
    if ($LASTEXITCODE -eq 0) {
        Write-Host "Dependencies OK!`n" -ForegroundColor Green
    } else {
        throw "Missing dependencies"
    }
} catch {
    Write-Host "Installing dependencies... This may take a few minutes." -ForegroundColor Yellow
    & $pythonCmd -m pip install -r requirements.txt
    if ($LASTEXITCODE -ne 0) {
        Write-Host "`nERROR: Failed to install dependencies!" -ForegroundColor Red
        Write-Host "Try running manually: $pythonCmd -m pip install -r requirements.txt`n" -ForegroundColor Yellow
        pause
        exit 1
    }
    Write-Host "`nDependencies installed!`n" -ForegroundColor Green
}

# Check if model exists
$modelPath = "models\crop_disease_model.h5"
if (-not (Test-Path $modelPath)) {
    Write-Host "WARNING: Model not found at $modelPath" -ForegroundColor Yellow
    Write-Host "The app will start but predictions won't work until you train a model." -ForegroundColor Yellow
    Write-Host "Run: $pythonCmd train_model.py`n" -ForegroundColor Yellow
}

# Start the Flask app
Write-Host "Starting Flask server..." -ForegroundColor Cyan
Write-Host "Server will be available at: http://localhost:5001" -ForegroundColor Green
Write-Host "Press Ctrl+C to stop the server`n" -ForegroundColor Yellow
Write-Host "========================================`n" -ForegroundColor Cyan

try {
    & $pythonCmd app.py
} catch {
    Write-Host "`nERROR: Failed to start server: $_" -ForegroundColor Red
    pause
    exit 1
}

