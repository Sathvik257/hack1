"""
Complete setup and training script
This will guide you through downloading and training the model
"""

import os
import sys
import subprocess

def check_dataset():
    """Check if dataset exists"""
    train_dir = os.path.join("dataset", "train")
    return os.path.exists(train_dir) and len(os.listdir(train_dir)) > 0

def setup_kaggle_instructions():
    """Print instructions for Kaggle setup"""
    print("\n" + "="*60)
    print("KAGGLE API SETUP REQUIRED")
    print("="*60)
    print("\nTo automatically download the dataset:")
    print("1. Go to: https://www.kaggle.com/settings")
    print("2. Scroll to 'API' section and click 'Create New Token'")
    print("3. Save kaggle.json to:", os.path.join(os.path.expanduser("~"), ".kaggle", "kaggle.json"))
    print("4. Run this script again")
    print("\n" + "="*60)

def download_via_kaggle():
    """Try to download via Kaggle API"""
    try:
        print("Attempting to download dataset via Kaggle API...")
        import kaggle
        
        dataset_name = "vipoooool/new-plant-diseases-dataset"
        raw_dir = "raw_dataset"
        
        os.makedirs(raw_dir, exist_ok=True)
        
        kaggle.api.dataset_download_files(
            dataset_name,
            path=raw_dir,
            unzip=True
        )
        
        # Organize it
        from organize_dataset import organize_manual_dataset
        return organize_manual_dataset(raw_dir, "dataset")
        
    except ImportError:
        print("Kaggle package not installed. Installing...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "kaggle"])
        return download_via_kaggle()
    except Exception as e:
        print(f"Download failed: {e}")
        return False

def main():
    """Main setup and training function"""
    print("\n" + "="*60)
    print("SMART CROP DISEASE DETECTION - SETUP & TRAINING")
    print("="*60 + "\n")
    
    # Check if dataset exists
    if check_dataset():
        print("✅ Dataset found!")
        classes = [d for d in os.listdir(os.path.join("dataset", "train")) 
                  if os.path.isdir(os.path.join("dataset", "train", d))]
        print(f"   Found {len(classes)} disease classes")
        print("\nProceeding to training...\n")
        train_model()
        return
    
    print("Dataset not found. Setting up...\n")
    
    # Try Kaggle download
    print("Attempting automatic download...")
    if download_via_kaggle():
        print("\n✅ Dataset downloaded and organized!")
        print("Proceeding to training...\n")
        train_model()
        return
    
    # If automatic download fails, provide manual instructions
    setup_kaggle_instructions()
    
    print("\n" + "="*60)
    print("MANUAL DOWNLOAD INSTRUCTIONS")
    print("="*60)
    print("\n1. Download the dataset manually from:")
    print("   https://www.kaggle.com/datasets/vipoooool/new-plant-diseases-dataset")
    print("\n2. Extract the zip file")
    print("\n3. Run this command to organize it:")
    print("   python organize_dataset.py <path_to_extracted_folder>")
    print("\n4. Then run:")
    print("   python train_model.py")
    print("\n" + "="*60)

def train_model():
    """Start training"""
    print("\n" + "="*60)
    print("STARTING MODEL TRAINING")
    print("="*60 + "\n")
    
    try:
        # Import and run training
        from train_model import train_model as train
        train()
    except Exception as e:
        print(f"\n❌ Training error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()

