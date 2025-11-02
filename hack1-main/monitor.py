"""
Real-time training monitor - run this to watch progress
"""

import os
import time

def monitor():
    print("\n" + "="*70)
    print("TRAINING MONITOR - Press Ctrl+C to exit")
    print("="*70 + "\n")
    
    quick_model = "models/crop_disease_model_quick.h5"
    full_model = "models/crop_disease_model.h5"
    
    try:
        while True:
            # Clear screen (works in most terminals)
            os.system('cls' if os.name == 'nt' else 'clear')
            
            print("="*70)
            print("TRAINING PROGRESS MONITOR")
            print("="*70 + "\n")
            
            # Check models
            if os.path.exists(full_model):
                size = os.path.getsize(full_model) / (1024 * 1024)
                print(f"✅ FULL MODEL READY! ({size:.2f} MB)")
                print("   → Web app fully functional!")
                print("\n[INFO] You can stop monitoring now.")
                break
            
            if os.path.exists(quick_model):
                size = os.path.getsize(quick_model) / (1024 * 1024)
                print(f"✅ QUICK MODEL READY! ({size:.2f} MB)")
                print("   → Web app should work now!")
                print("   → Testing images should work!")
            else:
                print("⏳ Model not ready yet...\n")
            
            # Check log
            if os.path.exists("quick_training_log.txt"):
                with open("quick_training_log.txt", "r", encoding="utf-8", errors="ignore") as f:
                    lines = f.readlines()
                    if lines:
                        print("Latest training output:")
                        print("-" * 70)
                        # Show last 12 lines
                        for line in lines[-12:]:
                            line = line.strip()
                            if line:
                                # Highlight important lines
                                if "Epoch" in line:
                                    print(f"📊 {line[:75]}")
                                elif "accuracy" in line.lower() or "loss" in line.lower():
                                    print(f"📈 {line[:75]}")
                                elif "saved" in line.lower() or "model" in line.lower():
                                    print(f"💾 {line[:75]}")
                                elif "SKIP" in line or "error" in line.lower():
                                    print(f"⚠️  {line[:75]}")
                                else:
                                    print(f"   {line[:75]}")
                        print("-" * 70)
            
            print("\n[INFO] Refreshing in 5 seconds... (Ctrl+C to stop)")
            time.sleep(5)
            
    except KeyboardInterrupt:
        print("\n\n[INFO] Monitoring stopped.")
        print("[INFO] Run 'python check_status.py' anytime to check status.")

if __name__ == "__main__":
    monitor()

