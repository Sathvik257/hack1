"""
Complete automation script to download dataset and train model
This script will attempt to download the dataset and train the model automatically
"""

import os
import sys
import json

def setup_kaggle_quick():
    """Try to set up Kaggle quickly"""
    print("\n" + "="*70)
    print("SETTING UP KAGGLE API FOR AUTOMATIC DOWNLOAD")
    print("="*70)
    print("\nTo download the dataset automatically, you need Kaggle API credentials.")
    print("\nQuick Setup:")
    print("1. Go to: https://www.kaggle.com/settings")
    print("2. Scroll to 'API' section")
    print("3. Click 'Create New Token' - this downloads kaggle.json")
    print("4. Save it to: " + os.path.join(os.path.expanduser("~"), ".kaggle", "kaggle.json"))
    print("\n" + "="*70)
    
    response = input("\nHave you set up Kaggle API? (yes/no): ").strip().lower()
    return response in ['yes', 'y']

def download_dataset():
    """Download dataset using Kaggle API"""
    try:
        import kaggle
        print("\n[INFO] Downloading dataset from Kaggle...")
        print("This may take 10-30 minutes depending on your internet speed...\n")
        
        dataset_name = "vipoooool/new-plant-diseases-dataset"
        raw_dir = "raw_dataset"
        
        os.makedirs(raw_dir, exist_ok=True)
        os.makedirs("dataset", exist_ok=True)
        
        # Download
        kaggle.api.dataset_download_files(
            dataset_name,
            path=raw_dir,
            unzip=True
        )
        
        print("\n[SUCCESS] Dataset downloaded! Organizing...")
        
        # Import organize function
        from organize_dataset import organize_manual_dataset
        success = organize_manual_dataset(raw_dir, "dataset")
        
        if success:
            print("\n[SUCCESS] Dataset organized successfully!")
            return True
        else:
            print("\n[WARNING] Dataset downloaded but organization had issues")
            return False
            
    except FileNotFoundError:
        print("\n[ERROR] Kaggle credentials not found!")
        print("Please set up Kaggle API (see instructions above)")
        return False
    except Exception as e:
        print(f"\n[ERROR] Download failed: {e}")
        return False

def train_model_now():
    """Train the model"""
    print("\n" + "="*70)
    print("STARTING MODEL TRAINING")
    print("="*70 + "\n")
    print("This will take a while (possibly hours) depending on your hardware...")
    print("Training will run for 20 epochs with early stopping.\n")
    
    try:
        from train_model import train_model
        train_model()
        print("\n" + "="*70)
        print("[SUCCESS] Training completed!")
        print("="*70)
        return True
    except Exception as e:
        print(f"\n[ERROR] Training failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main automation function"""
    print("\n" + "="*70)
    print("SMART CROP DISEASE DETECTION - AUTOMATED SETUP")
    print("="*70)
    
    # Check if dataset already exists
    train_dir = os.path.join("dataset", "train")
    if os.path.exists(train_dir) and len([d for d in os.listdir(train_dir) if os.path.isdir(os.path.join(train_dir, d))]) > 0:
        print("\n[INFO] Dataset already exists!")
        classes = [d for d in os.listdir(train_dir) if os.path.isdir(os.path.join(train_dir, d))]
        print(f"[INFO] Found {len(classes)} disease classes")
        
        # Check if model exists
        if os.path.exists("models/crop_disease_model.h5"):
            print("[INFO] Model already exists!")
            response = input("\nDo you want to retrain? (yes/no): ").strip().lower()
            if response not in ['yes', 'y']:
                print("\n[INFO] Keeping existing model. Run 'python app.py' to start the web app!")
                return
        
        # Train model
        if train_model_now():
            print("\n[SUCCESS] Everything is ready!")
            print("\nNext step: Run 'python app.py' to start the web application!")
        return
    
    # Dataset doesn't exist, try to download
    print("\n[INFO] Dataset not found. Need to download...")
    
    if setup_kaggle_quick():
        if download_dataset():
            print("\n[SUCCESS] Dataset ready!")
            
            # Ask if user wants to train now
            response = input("\nDo you want to train the model now? (yes/no): ").strip().lower()
            if response in ['yes', 'y']:
                train_model_now()
            else:
                print("\n[INFO] You can train later with: python train_model.py")
        else:
            print("\n[ERROR] Download failed. Please try manual download:")
            print("1. Download from: https://www.kaggle.com/datasets/vipoooool/new-plant-diseases-dataset")
            print("2. Extract it")
            print("3. Run: python organize_dataset.py <path_to_extracted_folder>")
            print("4. Run: python train_model.py")
    else:
        print("\n[INFO] Manual download option:")
        print("1. Download from: https://www.kaggle.com/datasets/vipoooool/new-plant-diseases-dataset")
        print("2. Extract the zip file")
        print("3. Run: python organize_dataset.py <path_to_extracted_folder>")
        print("4. Run: python train_model.py")

if __name__ == "__main__":
    main()

