"""
Quick script to check training status
"""

import os

def check_status():
    model_path = "models/crop_disease_model.h5"
    
    print("="*70)
    print("TRAINING STATUS CHECK")
    print("="*70)
    
    if os.path.exists(model_path):
        size_mb = os.path.getsize(model_path) / (1024 * 1024)
        print(f"\n[SUCCESS] Model file exists!")
        print(f"Location: {model_path}")
        print(f"Size: {size_mb:.2f} MB")
        print(f"\n[INFO] The model is ready! The web app should work now.")
        print(f"[INFO] Refresh your browser at: http://localhost:5001")
    else:
        print(f"\n[INFO] Model file not found yet.")
        print(f"[INFO] Training is still in progress or hasn't started.")
        print(f"[INFO] This can take 1-3 hours depending on your computer.")
        print(f"\n[INFO] Check training progress:")
        print(f"  - Look at the terminal where training is running")
        print(f"  - Or check training_log.txt file")
        print(f"\n[INFO] The web app is running at: http://localhost:5001")
        print(f"[INFO] You'll see 'Model not found' until training completes.")
    
    # Check for log file
    if os.path.exists("training_log.txt"):
        print(f"\n[INFO] Training log found. Last few lines:")
        print("-" * 70)
        try:
            with open("training_log.txt", "r", encoding="utf-8", errors="ignore") as f:
                lines = f.readlines()
                for line in lines[-5:]:
                    print(line.strip())
        except:
            pass
        print("-" * 70)
    
    print("\n" + "="*70)

if __name__ == "__main__":
    check_status()

