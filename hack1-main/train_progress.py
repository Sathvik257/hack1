"""
Monitor training progress in real-time
"""

import os
import time
import sys

def monitor_training():
    """Monitor training progress"""
    model_path = "models/crop_disease_model.h5"
    quick_model_path = "models/crop_disease_model_quick.h5"
    log_path = "training_log.txt"
    
    print("\n" + "="*70)
    print("TRAINING PROGRESS MONITOR")
    print("="*70)
    print("\nMonitoring training... Press Ctrl+C to stop\n")
    
    last_size = 0
    check_count = 0
    
    try:
        while True:
            check_count += 1
            
            # Check for model files
            if os.path.exists(quick_model_path):
                size = os.path.getsize(quick_model_path) / (1024 * 1024)
                print(f"✓ Quick model found! ({size:.2f} MB) - Ready for testing!")
                if not os.path.exists(model_path):
                    print("  → Copying quick model to main model path...")
                    import shutil
                    shutil.copy(quick_model_path, model_path)
                    print("  → Web app should now work!")
                break
            
            if os.path.exists(model_path):
                size = os.path.getsize(model_path) / (1024 * 1024)
                print(f"✓ Full model found! ({size:.2f} MB) - Training complete!")
                break
            
            # Check log file
            if os.path.exists(log_path):
                with open(log_path, 'r', encoding='utf-8', errors='ignore') as f:
                    lines = f.readlines()
                    if lines:
                        # Look for epoch information
                        for line in reversed(lines[-50:]):
                            if 'Epoch' in line and '/' in line:
                                print(f"\rCurrent status: {line.strip()[:80]}", end='', flush=True)
                                break
                        # Look for accuracy
                        for line in reversed(lines[-30:]):
                            if 'accuracy:' in line.lower() and 'loss:' in line.lower():
                                parts = line.split()
                                for i, part in enumerate(parts):
                                    if 'accuracy:' in part.lower() and i+1 < len(parts):
                                        acc = parts[i+1]
                                        if 'loss:' in line.lower():
                                            loss_idx = line.lower().find('loss:')
                                            if loss_idx != -1:
                                                loss = line[loss_idx:loss_idx+20].split()[1]
                                                print(f"\rLatest: Accuracy={acc}, Loss={loss[:6]}", end='', flush=True)
                                                break
                                break
            
            # Print status every 10 checks
            if check_count % 10 == 0:
                elapsed = check_count * 2  # 2 second intervals
                print(f"\r[Monitor] Checking... ({elapsed}s elapsed)", end='', flush=True)
            
            time.sleep(2)
            
    except KeyboardInterrupt:
        print("\n\n[INFO] Monitoring stopped.")
    
    print("\n" + "="*70)

if __name__ == "__main__":
    monitor_training()

