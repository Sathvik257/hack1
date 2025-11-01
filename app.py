from flask import Flask, render_template, request, jsonify
import numpy as np
from PIL import Image
import io
import base64
import tensorflow as tf
from tensorflow import keras
import os

app = Flask(__name__)

# Load the model (will be created if not exists)
MODEL_PATH = 'models/crop_disease_model.h5'

def get_class_names():
    """Get class names from dataset directory"""
    train_dir = os.path.join('dataset', 'train')
    if os.path.exists(train_dir):
        classes = [d for d in os.listdir(train_dir) 
                  if os.path.isdir(os.path.join(train_dir, d))]
        return sorted(classes)  # Sort for consistency
    
    # Fallback to default class names if dataset not found
    return [
        'Apple___Apple_scab', 'Apple___Black_rot', 'Apple___Cedar_apple_rust', 'Apple___healthy',
        'Blueberry___healthy', 'Cherry___healthy', 'Cherry___Powdery_mildew',
        'Corn___Cercospora_leaf_spot', 'Corn___Common_rust', 'Corn___healthy', 'Corn___Northern_Leaf_Blight',
        'Grape___Black_rot', 'Grape___Esca', 'Grape___healthy', 'Grape___Leaf_blight',
        'Peach___Bacterial_spot', 'Peach___healthy', 'Pepper,_bell___Bacterial_spot', 'Pepper,_bell___healthy',
        'Potato___Early_blight', 'Potato___healthy', 'Potato___Late_blight',
        'Raspberry___healthy', 'Soybean___healthy', 'Squash___Powdery_mildew',
        'Strawberry___healthy', 'Strawberry___Leaf_scorch',
        'Tomato___Bacterial_spot', 'Tomato___Early_blight', 'Tomato___healthy', 'Tomato___Late_blight',
        'Tomato___Leaf_Mold', 'Tomato___Septoria_leaf_spot', 'Tomato___Spider_mites',
        'Tomato___Target_Spot', 'Tomato___Tomato_mosaic_virus', 'Tomato___Tomato_Yellow_Leaf_Curl_Virus'
    ]

def load_model():
    """Load the trained model - tries quick model first, then full model"""
    # Try main model first
    if os.path.exists(MODEL_PATH):
        try:
            return keras.models.load_model(MODEL_PATH)
        except:
            pass
    
    # Try quick model as fallback
    quick_model_path = os.path.join('models', 'crop_disease_model_quick.h5')
    if os.path.exists(quick_model_path):
        try:
            return keras.models.load_model(quick_model_path)
        except:
            pass
    
    # No model available
    return None

model = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    global model
    
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image file provided'}), 400
        
        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': 'No image file selected'}), 400
        
        # Load model if not already loaded
        if model is None:
            model = load_model()
            if model is None:
                return jsonify({'error': 'Model not found. Please train the model first.'}), 500
        
        # Read and preprocess image
        image = Image.open(io.BytesIO(file.read()))
        image = image.convert('RGB')
        image = image.resize((224, 224))
        
        # Convert to array and normalize
        img_array = np.array(image) / 255.0
        img_array = np.expand_dims(img_array, axis=0)
        
        # Make prediction
        predictions = model.predict(img_array, verbose=0)
        
        # Get class names from dataset directory or model
        class_names = get_class_names()
        
        # Ensure we have enough class names
        if len(class_names) < len(predictions[0]):
            class_names.extend([f'Class_{i}' for i in range(len(class_names), len(predictions[0]))])
        
        # Get top 3 predictions
        top_3_indices = np.argsort(predictions[0])[-3:][::-1]
        results = []
        
        for idx in top_3_indices:
            results.append({
                'disease': class_names[idx] if idx < len(class_names) else f'Class_{idx}',
                'confidence': float(predictions[0][idx]) * 100
            })
        
        return jsonify({
            'success': True,
            'predictions': results
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Create models directory if it doesn't exist
    os.makedirs('models', exist_ok=True)
    app.run(debug=True, host='0.0.0.0', port=5001)

