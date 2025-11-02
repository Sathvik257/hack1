# Quick script to check if model training is complete
$modelPath = "models\crop_disease_model.h5"
$maxWait = 20  # minutes
$checkInterval = 30  # seconds

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "   Monitoring Training Progress" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

$elapsed = 0
$startTime = Get-Date

while ($elapsed -lt ($maxWait * 60)) {
    if (Test-Path $modelPath) {
        $size = (Get-Item $modelPath).Length / 1MB
        Write-Host "`n✅ MODEL TRAINING COMPLETE!" -ForegroundColor Green
        Write-Host "`nModel saved: $modelPath" -ForegroundColor White
        Write-Host "Size: $([math]::Round($size, 2)) MB" -ForegroundColor White
        Write-Host "`n👉 Refresh your browser at http://localhost:5001" -ForegroundColor Cyan
        Write-Host "👉 The app is now ready for predictions!`n" -ForegroundColor Green
        break
    }
    
    $elapsed = ((Get-Date) - $startTime).TotalSeconds
    $minutes = [math]::Floor($elapsed / 60)
    Write-Host "⏳ Training in progress... ($minutes min elapsed)" -ForegroundColor Yellow
    
    Start-Sleep -Seconds $checkInterval
}

if (-not (Test-Path $modelPath)) {
    Write-Host "`n⚠️  Model not ready yet after $maxWait minutes" -ForegroundColor Yellow
    Write-Host "Check the training window for progress." -ForegroundColor White
}

