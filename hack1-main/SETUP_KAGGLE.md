# Setting up Kaggle API for Dataset Download

To automatically download the dataset, you need to set up Kaggle API credentials:

## Step 1: Get Kaggle API Credentials

1. Go to [https://www.kaggle.com/settings](https://www.kaggle.com/settings)
2. Scroll down to the **"API"** section
3. Click **"Create New Token"** - this will download a `kaggle.json` file

## Step 2: Place the Credentials File

**For Windows:**
1. Create the folder: `C:\Users\<your-username>\.kaggle\` (if it doesn't exist)
2. Place the downloaded `kaggle.json` file in that folder
3. Make sure the path is: `C:\Users\<your-username>\.kaggle\kaggle.json`

**For Linux/Mac:**
```bash
mkdir -p ~/.kaggle
# Move your kaggle.json file to ~/.kaggle/kaggle.json
chmod 600 ~/.kaggle/kaggle.json
```

## Step 3: Run the Download Script

Once credentials are set up, run:
```bash
python download_dataset.py
```

## Alternative: Manual Download

If you prefer to download manually:

1. Go to: https://www.kaggle.com/datasets/vipoooool/new-plant-diseases-dataset
2. Click "Download" button (you may need to accept terms first)
3. Extract the downloaded zip file
4. Look for folders named `train` and `valid` (or `validation`)
5. Copy these folders to `dataset/train/` and `dataset/validation/` in this project

The structure should be:
```
dataset/
  train/
    Apple___Apple_scab/
      image1.jpg
      image2.jpg
    Apple___Black_rot/
      ...
  validation/
    Apple___Apple_scab/
      ...
```

Then run: `python train_model.py`

