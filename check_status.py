"""
Quick status checker
"""

import os

def check_status():
    print("\n" + "="*70)
    print("TRAINING STATUS")
    print("="*70)
    
    quick_model = "models/crop_disease_model_quick.h5"
    full_model = "models/crop_disease_model.h5"
    
    # Check models
    if os.path.exists(full_model):
        size = os.path.getsize(full_model) / (1024 * 1024)
        print(f"\n✅ FULL MODEL READY! ({size:.2f} MB)")
        print("   → Web app fully functional!")
        return True
    
    if os.path.exists(quick_model):
        size = os.path.getsize(quick_model) / (1024 * 1024)
        print(f"\n✅ QUICK MODEL READY! ({size:.2f} MB)")
        print("   → Web app should work now!")
        print("   → You can test it while full training continues")
        return True
    
    print("\n[WAIT] Model not ready yet...")
    
    # Check logs
    if os.path.exists("quick_training_log.txt"):
        print("\nQuick training log:")
        with open("quick_training_log.txt", "r", encoding="utf-8", errors="ignore") as f:
            lines = f.readlines()
            for line in lines[-10:]:
                if line.strip():
                    print(f"  {line.strip()[:80]}")
    
    print("\n" + "="*70)
    return False

if __name__ == "__main__":
    check_status()

