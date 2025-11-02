"""
Script to download and organize the Plant Diseases dataset from Kaggle
Before running this, make sure you have Kaggle API credentials set up.

Setup instructions:
1. Go to https://www.kaggle.com/settings
2. Scroll down to "API" section
3. Click "Create New Token" - this downloads kaggle.json
4. Place kaggle.json in your home directory:
   - Windows: C:/Users/<username>/.kaggle/kaggle.json
   - Linux/Mac: ~/.kaggle/kaggle.json
5. Install kaggle: pip install kaggle
"""

import os
import zipfile
import shutil
from pathlib import Path

def setup_dataset():
    """Download and organize the dataset"""
    print("Setting up Plant Diseases dataset from Kaggle...")
    
    # Dataset information
    dataset_name = "vipoooool/new-plant-diseases-dataset"
    dataset_dir = "dataset"
    raw_dir = "raw_dataset"
    
    try:
        import kaggle
        
        # Create directories
        os.makedirs(raw_dir, exist_ok=True)
        os.makedirs(dataset_dir, exist_ok=True)
        
        print(f"Downloading dataset: {dataset_name}")
        print("This may take a while depending on your internet speed...")
        
        # Download dataset
        kaggle.api.dataset_download_files(
            dataset_name,
            path=raw_dir,
            unzip=True
        )
        
        print("Dataset downloaded successfully!")
        print("Organizing dataset structure...")
        
        # Organize the dataset
        organize_dataset(raw_dir, dataset_dir)
        
        print("\n✅ Dataset setup complete!")
        print(f"Training data: {dataset_dir}/train/")
        print(f"Validation data: {dataset_dir}/validation/")
        
    except ImportError:
        print("ERROR: kaggle package not installed!")
        print("Install it with: pip install kaggle")
        return False
    except Exception as e:
        print(f"Error: {e}")
        print("\nIf download fails, you can manually:")
        print("1. Download the dataset from Kaggle")
        print("2. Extract it to a folder")
        print("3. Organize it in the structure: dataset/train/ and dataset/validation/")
        return False
    
    return True

def organize_dataset(raw_dir, dataset_dir):
    """Organize the downloaded dataset into train/validation structure"""
    
    # Common dataset structures from this Kaggle dataset
    possible_structures = [
        "New Plant Diseases Dataset(Augmented)/New Plant Diseases Dataset(Augmented)",
        "New Plant Diseases Dataset(Augmented)",
        "train",
        "valid",
        "test"
    ]
    
    train_dir = None
    val_dir = None
    
    # Find train and validation directories
    for root, dirs, files in os.walk(raw_dir):
        if "train" in dirs and os.path.exists(os.path.join(root, "train")):
            train_dir = os.path.join(root, "train")
            if os.path.exists(os.path.join(root, "valid")):
                val_dir = os.path.join(root, "valid")
            elif os.path.exists(os.path.join(root, "validation")):
                val_dir = os.path.join(root, "validation")
            break
    
    # If not found, check other common locations
    if not train_dir:
        for structure in possible_structures:
            full_path = os.path.join(raw_dir, structure)
            if os.path.exists(full_path):
                # Check if it contains train/valid subdirectories
                potential_train = os.path.join(full_path, "train")
                potential_valid = os.path.join(full_path, "valid")
                
                if os.path.exists(potential_train):
                    train_dir = potential_train
                    if os.path.exists(potential_valid):
                        val_dir = potential_valid
                    break
                # Or maybe this IS the train directory
                elif any(os.path.isdir(os.path.join(full_path, d)) for d in os.listdir(full_path)):
                    train_dir = full_path
                    break
    
    # Copy to final structure
    final_train = os.path.join(dataset_dir, "train")
    final_val = os.path.join(dataset_dir, "validation")
    
    if train_dir and os.path.exists(train_dir):
        print(f"Found training data at: {train_dir}")
        if os.path.exists(final_train):
            shutil.rmtree(final_train)
        shutil.copytree(train_dir, final_train)
        print(f"✅ Training data organized to: {final_train}")
        
        # Count classes
        classes = [d for d in os.listdir(final_train) if os.path.isdir(os.path.join(final_train, d))]
        print(f"Found {len(classes)} disease classes")
    
    if val_dir and os.path.exists(val_dir):
        print(f"Found validation data at: {val_dir}")
        if os.path.exists(final_val):
            shutil.rmtree(final_val)
        shutil.copytree(val_dir, final_val)
        print(f"✅ Validation data organized to: {final_val}")
    else:
        # If no validation set, create one by splitting train (80/20)
        print("No validation set found. Creating validation set from training data...")
        create_validation_split(final_train, final_val)

def create_validation_split(train_dir, val_dir):
    """Split training data into train/validation (80/20)"""
    import random
    
    os.makedirs(val_dir, exist_ok=True)
    
    classes = [d for d in os.listdir(train_dir) if os.path.isdir(os.path.join(train_dir, d))]
    
    for class_name in classes:
        class_train_dir = os.path.join(train_dir, class_name)
        class_val_dir = os.path.join(val_dir, class_name)
        os.makedirs(class_val_dir, exist_ok=True)
        
        images = [f for f in os.listdir(class_train_dir) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
        random.shuffle(images)
        
        # Move 20% to validation
        val_count = int(len(images) * 0.2)
        val_images = images[:val_count]
        
        for img in val_images:
            src = os.path.join(class_train_dir, img)
            dst = os.path.join(class_val_dir, img)
            shutil.move(src, dst)
        
        print(f"Moved {len(val_images)} images from {class_name} to validation")

if __name__ == "__main__":
    success = setup_dataset()
    if success:
        print("\n[SUCCESS] Ready to train! Run: python train_model.py")
    else:
        print("\n[ERROR] Dataset setup failed. Please check the instructions above.")

