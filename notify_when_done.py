"""
Monitor training and notify when model is ready
"""

import os
import time
import sys
from datetime import datetime

def notify_complete():
    """Show notification that training is complete"""
    print("\n" + "="*70)
    print("🎉" * 35)
    print("TRAINING COMPLETE!")
    print("🎉" * 35)
    print("="*70)
    print("\n✅ MODEL IS READY!")
    print("\nYour Smart Crop Disease Detection model has been trained successfully!")
    print("\nYou can now:")
    print("  ✓ Upload images to the web app at: http://localhost:5001")
    print("  ✓ Get disease predictions on crop images")
    print("  ✓ Test with real plant leaf images")
    print("\n" + "="*70 + "\n")
    
    # Try to play a system sound (Windows)
    try:
        if sys.platform == 'win32':
            import winsound
            # Play system notification sound
            winsound.MessageBeep(winsound.MB_ICONASTERISK)
            winsound.Beep(800, 500)  # Beep at 800Hz for 500ms
    except:
        pass

def monitor_and_notify():
    """Monitor for model file and notify when ready"""
    print("\n" + "="*70)
    print("TRAINING MONITOR - Will notify when complete")
    print("="*70)
    print("\nMonitoring for model completion...")
    print("Press Ctrl+C to stop monitoring\n")
    
    quick_model = "models/crop_disease_model_quick.h5"
    full_model = "models/crop_disease_model.h5"
    check_interval = 10  # Check every 10 seconds
    
    start_time = time.time()
    last_check = None
    
    try:
        while True:
            current_time = datetime.now().strftime("%H:%M:%S")
            
            # Check for models
            model_ready = False
            model_type = ""
            model_size = 0
            
            if os.path.exists(full_model):
                model_ready = True
                model_type = "FULL"
                model_size = os.path.getsize(full_model) / (1024 * 1024)
                
            elif os.path.exists(quick_model):
                model_ready = True
                model_type = "QUICK"
                model_size = os.path.getsize(quick_model) / (1024 * 1024)
                
                # Copy quick model to main path if full doesn't exist
                if not os.path.exists(full_model):
                    import shutil
                    shutil.copy(quick_model, full_model)
                    print(f"[{current_time}] Quick model copied to main model path")
            
            if model_ready:
                elapsed = time.time() - start_time
                minutes = int(elapsed // 60)
                seconds = int(elapsed % 60)
                
                notify_complete()
                print(f"Model Type: {model_type} MODEL")
                print(f"Model Size: {model_size:.2f} MB")
                print(f"Training Time: {minutes}m {seconds}s")
                print("\n✅ The web app is now ready to use!")
                print("   Open: http://localhost:5001")
                print("\n" + "="*70 + "\n")
                break
            
            # Show status every check
            status_msg = f"[{current_time}] Waiting for model... "
            if last_check:
                status_msg += f"(checked {int((time.time() - start_time) // 10)} times)"
            print(status_msg, end='\r')
            last_check = current_time
            
            time.sleep(check_interval)
            
    except KeyboardInterrupt:
        print("\n\n[INFO] Monitoring stopped by user.")
        print("[INFO] Training may still be running in background.")
        print("[INFO] Run 'python check_status.py' to check anytime.")

if __name__ == "__main__":
    monitor_and_notify()

