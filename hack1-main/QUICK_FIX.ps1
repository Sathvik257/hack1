# Quick fix script - Opens Python download and guides through setup
Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "   Quick Setup Guide" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

Write-Host "Step 1: Opening Python download page..." -ForegroundColor Yellow
Start-Process "https://www.python.org/downloads/"
Start-Sleep -Seconds 2

Write-Host "`nStep 2: Please install Python with these steps:" -ForegroundColor Green
Write-Host "   1. Click 'Download Python' button" -ForegroundColor White
Write-Host "   2. Run the installer" -ForegroundColor White
Write-Host "   3. CHECK THE BOX: 'Add Python to PATH' (very important!)" -ForegroundColor Yellow
Write-Host "   4. Click 'Install Now'" -ForegroundColor White
Write-Host "   5. Wait for installation to complete`n" -ForegroundColor White

Write-Host "Step 3: After installation completes:" -ForegroundColor Green
Write-Host "   - Close this PowerShell window" -ForegroundColor White
Write-Host "   - Open a NEW PowerShell window" -ForegroundColor White
Write-Host "   - Run: cd 'C:\Users\lokhe\Downloads\hack1-main\hack1-main'" -ForegroundColor Cyan
Write-Host "   - Run: .\setup_and_run.ps1`n" -ForegroundColor Cyan

Write-Host "Or just double-click: setup_and_run.bat" -ForegroundColor Green
Write-Host "`nPress any key when Python installation is complete..." -ForegroundColor Yellow
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

Write-Host "`nChecking for Python..." -ForegroundColor Cyan
$found = $false
$pythonCmds = @("python", "py", "python3")

foreach ($cmd in $pythonCmds) {
    try {
        $version = & $cmd --version 2>&1
        if ($LASTEXITCODE -eq 0) {
            Write-Host "✓ Python found! Version: $version" -ForegroundColor Green
            $found = $true
            
            Write-Host "`nInstalling dependencies (this takes 10-15 minutes)..." -ForegroundColor Yellow
            & $cmd -m pip install --upgrade pip --quiet
            & $cmd -m pip install -r requirements.txt
            
            if ($LASTEXITCODE -eq 0) {
                Write-Host "`n✓ Dependencies installed! Starting server..." -ForegroundColor Green
                Write-Host "`nServer will be at: http://localhost:5001" -ForegroundColor Cyan
                Write-Host "Press Ctrl+C to stop`n" -ForegroundColor Yellow
                
                & $cmd app.py
            } else {
                Write-Host "`nERROR: Failed to install dependencies" -ForegroundColor Red
                Write-Host "Try manually: $cmd -m pip install -r requirements.txt" -ForegroundColor Yellow
            }
            break
        }
    } catch {
        continue
    }
}

if (-not $found) {
    Write-Host "`nPython still not found. Please:" -ForegroundColor Red
    Write-Host "1. Make sure Python is installed" -ForegroundColor Yellow
    Write-Host "2. Check 'Add Python to PATH' during installation" -ForegroundColor Yellow
    Write-Host "3. Close and reopen PowerShell" -ForegroundColor Yellow
    Write-Host "4. Try again`n" -ForegroundColor Yellow
}

pause

