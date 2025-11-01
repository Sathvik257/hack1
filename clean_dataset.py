"""
Clean corrupted images from dataset
"""

import os
from PIL import Image

def clean_dataset(dataset_dir="dataset"):
    """Remove corrupted image files"""
    print("="*70)
    print("CLEANING CORRUPTED IMAGES FROM DATASET")
    print("="*70 + "\n")
    
    train_dir = os.path.join(dataset_dir, "train")
    val_dir = os.path.join(dataset_dir, "validation")
    
    corrupted_count = 0
    total_checked = 0
    
    for split_dir, split_name in [(train_dir, "train"), (val_dir, "validation")]:
        if not os.path.exists(split_dir):
            continue
        
        print(f"Checking {split_name} images...")
        
        for class_name in os.listdir(split_dir):
            class_dir = os.path.join(split_dir, class_name)
            if not os.path.isdir(class_dir):
                continue
            
            images = [f for f in os.listdir(class_dir) 
                     if f.lower().endswith(('.jpg', '.jpeg', '.png', '.JPG', '.JPEG', '.PNG'))]
            
            for img_name in images:
                img_path = os.path.join(class_dir, img_name)
                total_checked += 1
                
                try:
                    # Try to open and verify the image
                    with Image.open(img_path) as img:
                        img.verify()  # Verify it's a valid image
                except Exception as e:
                    # If it fails, it's corrupted - delete it
                    print(f"  [REMOVE] {split_name}/{class_name}/{img_name} - {str(e)[:50]}")
                    try:
                        os.remove(img_path)
                        corrupted_count += 1
                    except:
                        pass
        
        print(f"  [OK] {split_name} directory checked\n")
    
    print("="*70)
    print(f"CLEANING COMPLETE!")
    print(f"Total images checked: {total_checked}")
    print(f"Corrupted images removed: {corrupted_count}")
    print("="*70 + "\n")
    
    return corrupted_count

if __name__ == "__main__":
    clean_dataset()

