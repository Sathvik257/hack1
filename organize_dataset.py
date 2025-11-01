"""
Script to organize manually downloaded Plant Diseases dataset
Use this if you downloaded the dataset manually from Kaggle
"""

import os
import shutil
from pathlib import Path

def organize_manual_dataset(source_dir=".", target_dir="dataset"):
    """
    Organize manually downloaded dataset into proper structure
    
    Args:
        source_dir: Directory where you extracted the downloaded zip file
        target_dir: Target directory for organized dataset (default: dataset)
    """
    
    print("Organizing Plant Diseases dataset...")
    print(f"Looking for dataset in: {os.path.abspath(source_dir)}")
    
    # Create target directories
    train_target = os.path.join(target_dir, "train")
    val_target = os.path.join(target_dir, "validation")
    os.makedirs(train_target, exist_ok=True)
    os.makedirs(val_target, exist_ok=True)
    
    # Common patterns to find train/validation folders
    possible_train_names = ["train", "Train", "TRAIN", "training"]
    possible_val_names = ["valid", "Valid", "VALID", "validation", "Validation", "VAL", "test"]
    
    train_dir = None
    val_dir = None
    
    # Search for train and validation directories
    for root, dirs, files in os.walk(source_dir):
        # Skip if we're in target directory
        if target_dir in root:
            continue
            
        # Check current directory
        current_dir = os.path.basename(root)
        if current_dir in possible_train_names:
            train_dir = root
        elif current_dir in possible_val_names:
            val_dir = root
        
        # Check subdirectories
        for dir_name in dirs:
            full_path = os.path.join(root, dir_name)
            if dir_name in possible_train_names and train_dir is None:
                train_dir = full_path
            elif dir_name in possible_val_names and val_dir is None:
                val_dir = full_path
    
    # Also check if there's a nested structure like "New Plant Diseases Dataset(Augmented)/train"
    common_patterns = [
        "New Plant Diseases Dataset(Augmented)",
        "New Plant Diseases Dataset",
        "plant-diseases-dataset"
    ]
    
    for pattern in common_patterns:
        pattern_path = os.path.join(source_dir, pattern)
        if os.path.exists(pattern_path):
            train_candidate = os.path.join(pattern_path, "train")
            val_candidate = os.path.join(pattern_path, "valid")
            if os.path.exists(train_candidate) and train_dir is None:
                train_dir = train_candidate
            if os.path.exists(val_candidate) and val_dir is None:
                val_dir = val_candidate
    
    # Copy train data
    if train_dir and os.path.exists(train_dir):
        print(f"\nFound training data at: {train_dir}")
        
        # Count classes first
        classes = [d for d in os.listdir(train_dir) 
                  if os.path.isdir(os.path.join(train_dir, d))]
        
        if classes:
            print(f"Found {len(classes)} disease classes")
            print("Copying training data...")
            
            # Copy each class folder
            for class_name in classes:
                src = os.path.join(train_dir, class_name)
                dst = os.path.join(train_target, class_name)
                if os.path.exists(dst):
                    print(f"  Skipping {class_name} (already exists)")
                    continue
                shutil.copytree(src, dst)
                count = len([f for f in os.listdir(dst) if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
                print(f"  Copied {class_name}: {count} images")
            
            print(f"\n✅ Training data organized to: {train_target}")
        else:
            print("⚠️  No class folders found in training directory")
    else:
        print("❌ Could not find training data directory")
        print("Please ensure your dataset has a 'train' or 'Train' folder")
        return False
    
    # Copy validation data
    if val_dir and os.path.exists(val_dir):
        print(f"\nFound validation data at: {val_dir}")
        
        classes = [d for d in os.listdir(val_dir) 
                  if os.path.isdir(os.path.join(val_dir, d))]
        
        if classes:
            print(f"Found {len(classes)} disease classes in validation set")
            print("Copying validation data...")
            
            for class_name in classes:
                src = os.path.join(val_dir, class_name)
                dst = os.path.join(val_target, class_name)
                if os.path.exists(dst):
                    print(f"  Skipping {class_name} (already exists)")
                    continue
                shutil.copytree(src, dst)
                count = len([f for f in os.listdir(dst) if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
                print(f"  Copied {class_name}: {count} images")
            
            print(f"\n✅ Validation data organized to: {val_target}")
        else:
            print("⚠️  No class folders found in validation directory")
    else:
        print("\n⚠️  Could not find validation data directory")
        print("Will create validation set by splitting training data (80/20)...")
        create_validation_split(train_target, val_target)
    
    print("\n" + "="*50)
    print("✅ Dataset organization complete!")
    print(f"Training data: {train_target}")
    print(f"Validation data: {val_target}")
    print("\nYou can now run: python train_model.py")
    print("="*50)
    
    return True

def create_validation_split(train_dir, val_dir):
    """Split training data into train/validation (80/20)"""
    import random
    
    os.makedirs(val_dir, exist_ok=True)
    
    classes = [d for d in os.listdir(train_dir) if os.path.isdir(os.path.join(train_dir, d))]
    
    print(f"\nCreating validation split from {len(classes)} classes...")
    
    for class_name in classes:
        class_train_dir = os.path.join(train_dir, class_name)
        class_val_dir = os.path.join(val_dir, class_name)
        os.makedirs(class_val_dir, exist_ok=True)
        
        images = [f for f in os.listdir(class_train_dir) 
                 if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
        
        if len(images) == 0:
            continue
            
        random.shuffle(images)
        
        # Move 20% to validation
        val_count = max(1, int(len(images) * 0.2))
        val_images = images[:val_count]
        
        for img in val_images:
            src = os.path.join(class_train_dir, img)
            dst = os.path.join(class_val_dir, img)
            shutil.move(src, dst)
        
        print(f"  {class_name}: Moved {len(val_images)}/{len(images)} images to validation")

if __name__ == "__main__":
    import sys
    
    # Get source directory from command line or use current directory
    if len(sys.argv) > 1:
        source_dir = sys.argv[1]
    else:
        source_dir = input("Enter the path to your downloaded dataset folder (or press Enter for current directory): ").strip()
        if not source_dir:
            source_dir = "."
    
    if not os.path.exists(source_dir):
        print(f"❌ Error: Directory '{source_dir}' does not exist!")
        sys.exit(1)
    
    organize_manual_dataset(source_dir)

