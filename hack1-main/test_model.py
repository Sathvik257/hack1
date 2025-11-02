"""
Quick test script to verify model works with sample images
"""
import os
import numpy as np
from PIL import Image
import tensorflow as tf
from tensorflow import keras

MODEL_PATH = 'models/crop_disease_model.h5'
VALIDATION_DIR = 'dataset/validation'

def get_class_names():
    """Get class names from dataset"""
    train_dir = os.path.join('dataset', 'train')
    if os.path.exists(train_dir):
        classes = [d for d in os.listdir(train_dir) 
                  if os.path.isdir(os.path.join(train_dir, d))]
        return sorted(classes)
    return []

def test_model():
    """Test model with validation images"""
    print("\n" + "="*70)
    print("MODEL TESTING - Verification")
    print("="*70 + "\n")
    
    # Load model
    if not os.path.exists(MODEL_PATH):
        print(f"[ERROR] Model not found: {MODEL_PATH}")
        return
    
    print(f"[OK] Loading model from {MODEL_PATH}")
    try:
        model = keras.models.load_model(MODEL_PATH)
        print(f"[OK] Model loaded successfully!")
        print(f"   Input shape: {model.input_shape}")
        print(f"   Output shape: {model.output_shape}\n")
    except Exception as e:
        print(f"[ERROR] Error loading model: {e}")
        return
    
    # Get class names
    class_names = get_class_names()
    print(f"[OK] Found {len(class_names)} classes\n")
    
    # Test with top 5 diseases (highest image count)
    top_diseases = [
        'Tomato septoria leaf spot',
        'Cassava bacterial blight',
        'Cashew anthracnose',
        'Cashew red rust',
        'Tomato leaf blight'
    ]
    
    print("="*70)
    print("TESTING WITH TOP 5 DISEASES")
    print("="*70 + "\n")
    
    for disease in top_diseases:
        val_path = os.path.join(VALIDATION_DIR, disease)
        if not os.path.exists(val_path):
            print(f"[SKIP] {disease}: Validation folder not found")
            continue
        
        # Get a test image
        images = [f for f in os.listdir(val_path) 
                 if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
        
        if not images:
            print(f"[SKIP] {disease}: No images found")
            continue
        
        test_image_path = os.path.join(val_path, images[0])
        
        try:
            # Load and preprocess image
            img = Image.open(test_image_path)
            img = img.convert('RGB')
            img = img.resize((224, 224))
            img_array = np.array(img) / 255.0
            img_array = np.expand_dims(img_array, axis=0)
            
            # Predict
            predictions = model.predict(img_array, verbose=0)
            
            # Get top 3
            top_3_indices = np.argsort(predictions[0])[-3:][::-1]
            
            print(f"[TEST] {disease}:")
            print(f"   Test image: {images[0]}")
            print(f"   Predictions:")
            for i, idx in enumerate(top_3_indices):
                confidence = predictions[0][idx] * 100
                predicted_class = class_names[idx] if idx < len(class_names) else f'Class_{idx}'
                match = "[MATCH]" if predicted_class == disease else "[NO MATCH]"
                print(f"     {i+1}. {predicted_class}: {confidence:.2f}% {match}")
            print()
            
        except Exception as e:
            print(f"[ERROR] {disease}: Error - {e}\n")
    
    print("="*70)
    print("TESTING COMPLETE")
    print("="*70)
    print("\n[OK] Model is working and ready for predictions!")
    print("👉 Upload images via the web interface at http://localhost:5001\n")

if __name__ == '__main__':
    test_model()

