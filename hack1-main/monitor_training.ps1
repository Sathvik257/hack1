# Live training monitor - shows real-time updates
$modelPath = "models\crop_disease_model.h5"
$checkInterval = 5  # Check every 5 seconds

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "   LIVE TRAINING MONITOR" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "`nMonitoring training progress..." -ForegroundColor Yellow
Write-Host "Press Ctrl+C to stop monitoring`n" -ForegroundColor Gray
Write-Host "----------------------------------------`n" -ForegroundColor Gray

$startTime = Get-Date
$lastUpdate = $startTime

while ($true) {
    Clear-Host
    
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host "   LIVE TRAINING MONITOR" -ForegroundColor Cyan
    Write-Host "========================================" -ForegroundColor Cyan
    
    # Calculate elapsed time
    $elapsed = (Get-Date) - $startTime
    $minutes = [math]::Floor($elapsed.TotalMinutes)
    $seconds = $elapsed.Seconds
    
    Write-Host "`n⏱️  Time Elapsed: $minutes minutes $seconds seconds" -ForegroundColor Yellow
    Write-Host "🔄 Check Interval: Every $checkInterval seconds`n" -ForegroundColor Gray
    
    # Check for model file
    if (Test-Path $modelPath) {
        $file = Get-Item $modelPath
        $size = $file.Length / 1MB
        
        Write-Host "`n✅✅✅ TRAINING COMPLETE! ✅✅✅`n" -ForegroundColor Green
        Write-Host "Model File Details:" -ForegroundColor Cyan
        Write-Host "  • Name: $($file.Name)" -ForegroundColor White
        Write-Host "  • Size: $([math]::Round($size, 2)) MB" -ForegroundColor White
        Write-Host "  • Created: $($file.LastWriteTime)" -ForegroundColor White
        Write-Host "  • Location: $($file.DirectoryName)" -ForegroundColor White
        
        Write-Host "`n" + ("="*40) -ForegroundColor Green
        Write-Host "👉 NEXT STEPS:" -ForegroundColor Yellow
        Write-Host "   1. Refresh your browser at http://localhost:5001" -ForegroundColor Cyan
        Write-Host "   2. Upload images to get predictions!" -ForegroundColor Cyan
        Write-Host ("="*40) -ForegroundColor Green
        
        Write-Host "`n✅ Your app is now fully functional!`n" -ForegroundColor Green
        
        # Open browser
        Start-Process "http://localhost:5001" -ErrorAction SilentlyContinue
        
        Write-Host "`nPress any key to exit monitor..." -ForegroundColor Gray
        $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
        break
    }
    
    # Check Python processes
    $pythonProcs = Get-Process python -ErrorAction SilentlyContinue
    $procCount = $pythonProcs.Count
    
    Write-Host "📊 Current Status:" -ForegroundColor Cyan
    if ($procCount -gt 0) {
        Write-Host "  ✅ Training: ACTIVE" -ForegroundColor Green
        Write-Host "  🔢 Python Processes: $procCount" -ForegroundColor White
        
        # Show process details
        foreach ($proc in $pythonProcs | Select-Object -First 3) {
            $cpu = $proc.CPU
            $mem = [math]::Round($proc.WS / 1MB, 2)
            Write-Host "     • PID: $($proc.Id) | CPU: ${cpu}s | Memory: ${mem} MB" -ForegroundColor Gray
        }
    } else {
        Write-Host "  ⚠️  Training: NO ACTIVE PROCESSES" -ForegroundColor Yellow
        Write-Host "     (Training may have finished or encountered an error)" -ForegroundColor Gray
    }
    
    # Check models directory
    Write-Host "`n📁 Models Directory:" -ForegroundColor Cyan
    $modelsDir = Get-ChildItem "models" -ErrorAction SilentlyContinue
    if ($modelsDir) {
        foreach ($file in $modelsDir | Select-Object -First 5) {
            $size = [math]::Round($file.Length / 1MB, 2)
            Write-Host "  • $($file.Name) ($size MB) - $($file.LastWriteTime)" -ForegroundColor White
        }
    } else {
        Write-Host "  • No model files yet..." -ForegroundColor Gray
    }
    
    # Progress estimate
    Write-Host "`n⏳ Progress Estimate:" -ForegroundColor Cyan
    if ($minutes -lt 5) {
        Write-Host "  • Early stage (initialization)" -ForegroundColor Yellow
    } elseif ($minutes -lt 10) {
        Write-Host "  • Training in progress (~25-50% complete)" -ForegroundColor Yellow
    } elseif ($minutes -lt 15) {
        Write-Host "  • Training in progress (~50-75% complete)" -ForegroundColor Yellow
    } elseif ($minutes -lt 20) {
        Write-Host "  • Nearly complete (~75-90% complete)" -ForegroundColor Yellow
    } else {
        Write-Host "  • Extended training (may take longer)" -ForegroundColor Yellow
    }
    
    Write-Host "`n🔄 Refreshing in $checkInterval seconds..." -ForegroundColor Gray
    Write-Host "   (Last checked: $(Get-Date -Format 'HH:mm:ss'))" -ForegroundColor Gray
    Write-Host "`nPress Ctrl+C to stop monitoring`n" -ForegroundColor DarkGray
    
    Start-Sleep -Seconds $checkInterval
}

