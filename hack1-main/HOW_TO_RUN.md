# How to Run the App 🚀

## Step 1: Install Python (if not already installed)

1. **Download Python:**
   - Go to: https://www.python.org/downloads/
   - Download Python 3.8 or higher (recommended: latest version)

2. **Install Python:**
   - Run the installer
   - **IMPORTANT:** Check the box "Add Python to PATH" during installation
   - Click "Install Now"

3. **Verify Installation:**
   - Open Command Prompt or PowerShell
   - Type: `python --version`
   - You should see something like: `Python 3.x.x`

## Step 2: Install Dependencies

1. **Open Command Prompt or PowerShell**
2. **Navigate to the project folder:**
   ```bash
   cd "C:\Users\lokhe\Downloads\hack1-main\hack1-main"
   ```

3. **Install required packages:**
   ```bash
   python -m pip install -r requirements.txt
   ```
   
   This will install:
   - Flask (web framework)
   - TensorFlow (machine learning)
   - NumPy (numerical computing)
   - Pillow (image processing)
   - And other dependencies

   **Note:** This may take 10-15 minutes, especially for TensorFlow.

## Step 3: Run the App

### Easy Way (Windows):
Double-click `run_app.bat` in the project folder.

### Manual Way:
Open Command Prompt/PowerShell in the project folder and run:
```bash
python app.py
```

### What to Expect:
- The server will start on **http://localhost:5001**
- Open your web browser and go to: `http://localhost:5001`
- You'll see the web interface for crop disease detection

## Step 4: Train a Model (Required for Predictions)

**Note:** The app needs a trained model to make predictions. If you see "Model not found" error:

1. **Organize your dataset** (if you have one):
   ```bash
   python organize_dataset.py
   ```

2. **Train the model:**
   ```bash
   python train_model.py
   ```
   
   **Warning:** Training can take several hours depending on your computer.

## Troubleshooting

### "Python is not recognized"
- Python is not in your PATH
- Reinstall Python and make sure to check "Add Python to PATH"
- Or add Python manually to your system PATH

### "Module not found" errors
- Install dependencies: `python -m pip install -r requirements.txt`
- Make sure you're in the correct directory

### "Model not found"
- You need to train a model first (see Step 4)
- The app will still run, but predictions won't work

### Port 5001 already in use
- Close other programs using port 5001
- Or edit `app.py` and change `port=5001` to a different number (like `port=5002`)

### Training is very slow
- This is normal! Training deep learning models takes time
- Consider using a GPU if available
- Or reduce the number of epochs in `train_model.py`

## Quick Start (Once Python is Installed)

```bash
# 1. Navigate to project folder
cd "C:\Users\lokhe\Downloads\hack1-main\hack1-main"

# 2. Install dependencies
python -m pip install -r requirements.txt

# 3. Run the app
python app.py
```

Then open: http://localhost:5001

---

**Need help?** Check the main README.md for more details about dataset setup and training.

