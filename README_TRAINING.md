# Training Status & Notifications

## Quick Training Mode

The project uses a **quick training mode** that creates a working model in 30-60 minutes.

## Monitor Training

### Option 1: Get Notified When Done
```bash
python notify_when_done.py
```
- Monitors training automatically
- **Alerts you when model is ready** (sound + message)
- Shows training completion summary

### Option 2: Check Status Anytime
```bash
python check_status.py
```
- Quick status check
- Shows if model is ready
- Displays recent training log

### Option 3: Real-time Monitor
```bash
python monitor.py
```
- Live training progress
- Refreshes every 5 seconds
- Shows latest training output

## Model Files

- **Quick Model**: `models/crop_disease_model_quick.h5` (created first, ~30-60 min)
- **Full Model**: `models/crop_disease_model.h5` (created when ready)

The web app automatically uses whichever model is available.

## Training Progress

Training runs in the background and creates checkpoints. Even if you close the terminal, you can check status anytime.

## Once Model is Ready

1. ✅ Model file will appear in `models/` folder
2. ✅ Web app at http://localhost:5001 will automatically work
3. ✅ You can start uploading and testing images!

## Current Training Settings

- **Epochs**: 3 (quick mode)
- **Batch Size**: 16
- **Steps per Epoch**: Up to 100 (limited for speed)
- **Estimated Time**: 30-60 minutes

