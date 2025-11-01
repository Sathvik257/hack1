# Quick Start Guide 🚀

## Step 1: Download the Dataset

**Download from Kaggle:**
1. Go to: https://www.kaggle.com/datasets/vipoooool/new-plant-diseases-dataset
2. Click the **"Download"** button (you may need to sign in and accept terms)
3. Wait for download to complete (file will be large - several GB)

## Step 2: Extract and Organize

**Extract the zip file** to any folder, then run:

```bash
python organize_dataset.py
```

When prompted, enter the path to the extracted folder (or just press Enter if it's in the current directory).

**OR** if you know the exact path:

```bash
python organize_dataset.py "C:\path\to\extracted\folder"
```

## Step 3: Train the Model

Once the dataset is organized:

```bash
python train_model.py
```

**Note:** Training takes time (hours depending on your computer). It will:
- Train for 20 epochs (or until early stopping)
- Save the best model automatically
- Show progress during training

## Step 4: Run the Web App

After training completes:

```bash
python app.py
```

Then open: **http://localhost:5001**

## All-in-One Commands

**WHERE TO RUN THESE COMMANDS:**
- Open **Command Prompt** or **PowerShell** or **Terminal**
- Navigate to your project folder:
  ```bash
  cd C:\Users\suggu\Downloads\hackathon
  ```
- Then run the commands below:

**If you want to do everything step by step:**
```bash
# 1. Organize dataset (after downloading and extracting)
# Make sure you're in the hackathon folder first!
python organize_dataset.py

# 2. Train model
python train_model.py

# 3. Run web app
python app.py
```

**How to open Command Prompt/PowerShell:**
- Press `Windows Key + R`
- Type `cmd` or `powershell` and press Enter
- Or right-click the project folder and select "Open in Terminal" / "Open PowerShell window here"

---

## Troubleshooting

**"Dataset not found" error:**
- Make sure you extracted the zip file
- Check that the folder contains "train" or "Train" subfolder
- Try running `organize_dataset.py` with the full path

**Training is slow:**
- This is normal! Training can take hours
- Consider reducing epochs in `train_model.py` (line 33: `EPOCHS = 10`)
- Or use a smaller batch size (line 32: `BATCH_SIZE = 16`)

**Out of memory:**
- Reduce batch size in `train_model.py` (line 32)
- Close other applications
- Consider training on a GPU if available

