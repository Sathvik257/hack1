"""
Simple script to start the Flask server
"""

import subprocess
import sys
import os

print("\n" + "="*70)
print("STARTING FLASK WEB SERVER")
print("="*70)
print("\nStarting server on http://localhost:5001")
print("Press Ctrl+C to stop the server\n")
print("="*70 + "\n")

# Change to project directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Start Flask app
try:
    subprocess.run([sys.executable, "app.py"])
except KeyboardInterrupt:
    print("\n\n[INFO] Server stopped.")
except Exception as e:
    print(f"\n[ERROR] Failed to start server: {e}")

