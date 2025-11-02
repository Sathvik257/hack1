"""
Organize the archive folder dataset into train/validation structure
"""

import os
import shutil
import random

def organize_archive_dataset(archive_dir="archive", target_dir="dataset", train_ratio=0.8):
    """
    Organize archive folder into train/validation structure
    
    Args:
        archive_dir: Source directory with disease class folders
        target_dir: Target directory (default: dataset)
        train_ratio: Ratio for training split (default: 0.8 = 80%)
    """
    
    print("="*70)
    print("ORGANIZING DATASET FROM ARCHIVE FOLDER")
    print("="*70 + "\n")
    
    if not os.path.exists(archive_dir):
        print(f"[ERROR] Archive folder '{archive_dir}' not found!")
        return False
    
    # Create target directories
    train_target = os.path.join(target_dir, "train")
    val_target = os.path.join(target_dir, "validation")
    
    # Remove existing if needed
    if os.path.exists(train_target):
        print(f"[INFO] Removing existing {train_target}...")
        shutil.rmtree(train_target)
    if os.path.exists(val_target):
        print(f"[INFO] Removing existing {val_target}...")
        shutil.rmtree(val_target)
    
    os.makedirs(train_target, exist_ok=True)
    os.makedirs(val_target, exist_ok=True)
    
    # Get all disease class folders
    classes = [d for d in os.listdir(archive_dir) 
              if os.path.isdir(os.path.join(archive_dir, d))]
    
    if len(classes) == 0:
        print("[ERROR] No class folders found in archive directory!")
        return False
    
    print(f"[INFO] Found {len(classes)} disease classes")
    print("[INFO] Splitting into train/validation (80/20)...\n")
    
    total_images = 0
    total_train = 0
    total_val = 0
    
    for class_name in sorted(classes):
        class_dir = os.path.join(archive_dir, class_name)
        
        # Get all image files
        images = [f for f in os.listdir(class_dir) 
                 if f.lower().endswith(('.jpg', '.jpeg', '.png', '.JPG', '.JPEG', '.PNG'))]
        
        if len(images) == 0:
            print(f"  [SKIP] {class_name}: No images found")
            continue
        
        # Shuffle and split
        random.seed(42)  # For reproducibility
        random.shuffle(images)
        
        split_idx = int(len(images) * train_ratio)
        train_images = images[:split_idx]
        val_images = images[split_idx:]
        
        # Create directories
        train_class_dir = os.path.join(train_target, class_name)
        val_class_dir = os.path.join(val_target, class_name)
        os.makedirs(train_class_dir, exist_ok=True)
        os.makedirs(val_class_dir, exist_ok=True)
        
        # Copy training images
        for img in train_images:
            src = os.path.join(class_dir, img)
            dst = os.path.join(train_class_dir, img)
            shutil.copy2(src, dst)
        
        # Copy validation images
        for img in val_images:
            src = os.path.join(class_dir, img)
            dst = os.path.join(val_class_dir, img)
            shutil.copy2(src, dst)
        
        total_images += len(images)
        total_train += len(train_images)
        total_val += len(val_images)
        
        print(f"  [OK] {class_name}: {len(train_images)} train, {len(val_images)} validation (total: {len(images)})")
    
    print("\n" + "="*70)
    print("DATASET ORGANIZATION COMPLETE!")
    print("="*70)
    print(f"Total classes: {len(classes)}")
    print(f"Total images: {total_images}")
    print(f"Training images: {total_train} ({total_train/total_images*100:.1f}%)")
    print(f"Validation images: {total_val} ({total_val/total_images*100:.1f}%)")
    print(f"\nTraining data: {train_target}")
    print(f"Validation data: {val_target}")
    print("\n" + "="*70)
    print("[SUCCESS] Ready to train! Run: python train_model.py")
    print("="*70 + "\n")
    
    return True

if __name__ == "__main__":
    import sys
    
    archive_dir = "archive"
    if len(sys.argv) > 1:
        archive_dir = sys.argv[1]
    
    if not os.path.exists(archive_dir):
        print(f"[ERROR] Directory '{archive_dir}' not found!")
        print(f"\nUsage: python organize_archive.py [archive_folder_path]")
        sys.exit(1)
    
    organize_archive_dataset(archive_dir)

