"""
Fully automated setup - downloads dataset and trains model if possible
"""

import os
import sys

def check_and_download():
    """Try to download dataset"""
    print("\n" + "="*70)
    print("AUTOMATED DATASET DOWNLOAD & TRAINING")
    print("="*70 + "\n")
    
    # Check if dataset exists
    train_dir = os.path.join("dataset", "train")
    if os.path.exists(train_dir):
        classes = [d for d in os.listdir(train_dir) if os.path.isdir(os.path.join(train_dir, d))]
        if len(classes) > 0:
            print(f"[SUCCESS] Dataset already exists with {len(classes)} classes!")
            return True
    
    # Try Kaggle download
    print("[INFO] Attempting to download dataset from Kaggle...")
    try:
        import kaggle
        
        dataset_name = "vipoooool/new-plant-diseases-dataset"
        raw_dir = "raw_dataset"
        
        os.makedirs(raw_dir, exist_ok=True)
        os.makedirs("dataset", exist_ok=True)
        
        print("[INFO] This may take 10-30 minutes...")
        kaggle.api.dataset_download_files(
            dataset_name,
            path=raw_dir,
            unzip=True
        )
        
        print("[SUCCESS] Download complete! Organizing...")
        
        from organize_dataset import organize_manual_dataset
        if organize_manual_dataset(raw_dir, "dataset"):
            print("[SUCCESS] Dataset organized!")
            return True
        
    except FileNotFoundError:
        print("\n[INFO] Kaggle credentials not found.")
        print("[INFO] For automatic download, set up Kaggle API:")
        print("  1. Get kaggle.json from https://www.kaggle.com/settings")
        print("  2. Save to: " + os.path.join(os.path.expanduser("~"), ".kaggle", "kaggle.json"))
        print("\n[INFO] Or download manually and run:")
        print("  python organize_dataset.py <path_to_extracted_folder>")
        return False
    except Exception as e:
        print(f"[ERROR] Download failed: {e}")
        print("\n[INFO] Please download manually from:")
        print("  https://www.kaggle.com/datasets/vipoooool/new-plant-diseases-dataset")
        print("Then run: python organize_dataset.py <extracted_folder_path>")
        return False
    
    return False

def train_if_ready():
    """Train model if dataset is ready"""
    train_dir = os.path.join("dataset", "train")
    
    if not os.path.exists(train_dir):
        print("[ERROR] Dataset not ready for training!")
        return False
    
    classes = [d for d in os.listdir(train_dir) if os.path.isdir(os.path.join(train_dir, d))]
    if len(classes) == 0:
        print("[ERROR] No classes found in dataset!")
        return False
    
    print(f"\n[INFO] Found {len(classes)} classes - ready to train!")
    print("[INFO] Starting model training...")
    print("[INFO] This will take a while (possibly hours)...\n")
    
    try:
        from train_model import train_model
        train_model()
        print("\n[SUCCESS] Training completed!")
        return True
    except Exception as e:
        print(f"\n[ERROR] Training failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main automated function"""
    # Step 1: Download dataset
    dataset_ready = check_and_download()
    
    if not dataset_ready:
        print("\n" + "="*70)
        print("SETUP INCOMPLETE")
        print("="*70)
        print("\nTo complete setup:")
        print("1. Download dataset manually from:")
        print("   https://www.kaggle.com/datasets/vipoooool/new-plant-diseases-dataset")
        print("2. Extract the zip file")
        print("3. Run: python organize_dataset.py <path_to_extracted_folder>")
        print("4. Run: python train_model.py")
        print("\n" + "="*70)
        return
    
    # Step 2: Train model
    print("\n" + "="*70)
    response = input("Dataset ready! Train model now? (yes/no, default=yes): ").strip().lower()
    if response not in ['no', 'n']:
        train_if_ready()
    else:
        print("\n[INFO] You can train later with: python train_model.py")
    
    print("\n[SUCCESS] Setup complete!")
    print("[INFO] Run 'python app.py' to start the web application!")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[INFO] Setup interrupted by user")
    except EOFError:
        # Non-interactive mode - just try download
        print("\n[INFO] Non-interactive mode - attempting download only...")
        if check_and_download():
            print("[SUCCESS] Dataset ready! Run 'python train_model.py' to train")

