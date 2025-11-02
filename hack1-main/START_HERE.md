# 🚀 START HERE - Quick Setup Guide

## ⚠️ Current Status

**Python is not installed** on your system. You need to install Python first before running the app.

## ✅ Quick Steps to Run Everything

### 1️⃣ Install Python (Required - 5 minutes)

1. **Download Python:**
   - Visit: https://www.python.org/downloads/
   - Click "Download Python" (latest version)

2. **Install Python:**
   - Run the downloaded installer
   - ✅ **IMPORTANT:** Check the box "**Add Python to PATH**"
   - Click "Install Now"
   - Wait for installation to complete

3. **Verify Installation:**
   - Close and reopen PowerShell/Command Prompt
   - Type: `python --version`
   - You should see: `Python 3.x.x`

### 2️⃣ Run Everything (One Command!)

After Python is installed, simply double-click:
```
setup_and_run.bat
```

Or run in PowerShell:
```powershell
.\setup_and_run.ps1
```

**This script will automatically:**
- ✅ Check for Python
- ✅ Install all dependencies (Flask, TensorFlow, etc.)
- ✅ Start the web server
- ✅ Open the app in your browser

### 3️⃣ Use the App

1. The server will start automatically
2. Open your browser to: **http://localhost:5001**
3. Upload a crop leaf image to detect diseases!

## 📋 What Gets Installed

The setup script will install:
- Flask (web framework)
- TensorFlow (machine learning - large download ~500MB)
- NumPy, Pillow, and other dependencies

**Note:** First-time installation takes 10-15 minutes due to TensorFlow.

## ⚠️ About the Model

- The app needs a **trained model** to make predictions
- If you see "Model not found", the app will still run but predictions won't work
- To train a model: `python train_model.py` (takes several hours)

## 🆘 Troubleshooting

### "Python not found" error
- Make sure Python is installed and added to PATH
- Restart your terminal after installing Python
- Try: `python --version` to verify

### Installation is slow
- Normal! TensorFlow is a large package (~500MB)
- First installation can take 10-15 minutes
- Be patient and let it finish

### Port 5001 already in use
- Close other programs using that port
- Or change the port in `app.py` (line 122)

### Need help?
- Check `README.md` for detailed documentation
- Check `HOW_TO_RUN.md` for more troubleshooting tips

---

## 🎯 Summary

**Once Python is installed, just run:**
```bash
.\setup_and_run.bat
```

Everything else is automated! 🎉

