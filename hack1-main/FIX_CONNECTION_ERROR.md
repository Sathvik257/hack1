# 🔧 Fix "Connection Refused" Error

## The Problem
You're seeing `ERR_CONNECTION_REFUSED` because **Python is not installed** or not in your PATH. The Flask server can't start without Python.

## ✅ Quick Fix (5 minutes)

### Step 1: Install Python

**Option A: Automatic Download (Easiest)**
1. Run this in PowerShell to open the download page:
   ```powershell
   Start-Process "https://www.python.org/downloads/"
   ```
2. Click "Download Python" (latest version)
3. **IMPORTANT:** Check "Add Python to PATH" during installation
4. Click "Install Now"
5. Wait for installation to complete

**Option B: Manual**
- Go to: https://www.python.org/downloads/
- Download and install Python 3.8 or higher
- **Make sure to check "Add Python to PATH"**

### Step 2: Restart Your Terminal
- **Close** your current PowerShell/Command Prompt window
- **Open a new one** (this is important so PATH updates)

### Step 3: Verify Python Works
Open a new PowerShell window and type:
```powershell
python --version
```
You should see: `Python 3.x.x`

If you see an error, Python wasn't added to PATH. Reinstall Python and make sure to check "Add Python to PATH".

### Step 4: Run the App
Navigate to your project folder:
```powershell
cd "C:\Users\lokhe\Downloads\hack1-main\hack1-main"
```

Then run:
```powershell
.\setup_and_run.ps1
```

This will:
1. Install all dependencies (takes 10-15 minutes first time)
2. Start the Flask server
3. Server will be available at http://localhost:5001

### Step 5: Open in Browser
Once you see "Running on http://0.0.0.0:5001", open your browser to:
```
http://localhost:5001
```

## 🚀 One-Command Solution (After Python is Installed)

After installing Python and restarting your terminal:
```powershell
cd "C:\Users\lokhe\Downloads\hack1-main\hack1-main"; .\setup_and_run.ps1
```

## ⚠️ Still Having Issues?

### "Python not found" after installing
1. Make sure you checked "Add Python to PATH" during installation
2. Restart your terminal (close and reopen)
3. Try: `python --version` again
4. If still not working, add Python manually to PATH:
   - Find where Python installed (usually `C:\Users\YourName\AppData\Local\Programs\Python\Python3xx`)
   - Add that folder to your System PATH

### Server won't start
- Check if port 5001 is already in use
- Make sure dependencies are installed: `python -m pip install -r requirements.txt`

### Still stuck?
Check `START_HERE.md` for more detailed help.

