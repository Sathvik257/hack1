"""
Ultra-fast training - minimal epochs, maximum speed
Trains in 10-20 minutes instead of 30-60
"""

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from tensorflow.keras.preprocessing.image import ImageDataGenerator
import os

# Configuration - ULTRA FAST
DATASET_DIR = 'dataset'
TRAIN_DIR = os.path.join(DATASET_DIR, 'train')
VALIDATION_DIR = os.path.join(DATASET_DIR, 'validation')
MODEL_DIR = 'models'
MODEL_PATH = os.path.join(MODEL_DIR, 'crop_disease_model.h5')

IMG_SIZE = 224
BATCH_SIZE = 256  # Maximum batch size for speed
EPOCHS = 1  # Single epoch - absolute fastest

def create_model(num_classes):
    """Create a simple fast model"""
    model = keras.Sequential([
        # Base model - MobileNetV2 (pre-trained)
        keras.applications.MobileNetV2(
            weights='imagenet',
            include_top=False,
            input_shape=(IMG_SIZE, IMG_SIZE, 3),
            pooling='avg'  # Global average pooling built-in
        ),
        
        # Simple output layer
        layers.Dense(num_classes, activation='softmax')
    ])
    
    # Keep base model frozen for speed
    model.layers[0].trainable = False
    
    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=0.01),  # Higher LR for speed
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    
    return model

def get_num_classes():
    """Get number of classes"""
    if os.path.exists(TRAIN_DIR):
        classes = [d for d in os.listdir(TRAIN_DIR) 
                  if os.path.isdir(os.path.join(TRAIN_DIR, d))]
        return len(classes)
    return 22

def train_ultra_fast():
    """Ultra-fast training"""
    print("\n" + "="*70)
    print("🚀 ULTRA-FAST TRAINING MODE")
    print("="*70 + "\n")
    
    os.makedirs(MODEL_DIR, exist_ok=True)
    
    if not os.path.exists(TRAIN_DIR):
        print(f"Error: Training directory '{TRAIN_DIR}' not found!")
        return False
    
    num_classes = get_num_classes()
    print(f"Classes: {num_classes}")
    
    # Minimal data processing
    train_datagen = ImageDataGenerator(rescale=1./255)
    validation_datagen = ImageDataGenerator(rescale=1./255)
    
    # Create generators
    train_generator = train_datagen.flow_from_directory(
        TRAIN_DIR,
        target_size=(IMG_SIZE, IMG_SIZE),
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        shuffle=True
    )
    
    validation_generator = None
    if os.path.exists(VALIDATION_DIR):
        validation_generator = validation_datagen.flow_from_directory(
            VALIDATION_DIR,
            target_size=(IMG_SIZE, IMG_SIZE),
            batch_size=BATCH_SIZE,
            class_mode='categorical',
            shuffle=False
        )
    
    num_train = train_generator.samples
    num_val = validation_generator.samples if validation_generator else 0
    
    print(f"\nDataset: {num_train:,} train, {num_val:,} validation")
    print(f"Config: {EPOCHS} epochs, batch size {BATCH_SIZE}")
    print(f"Estimated time: 10-20 minutes\n")
    
    # Create model
    print("Creating model...")
    model = create_model(num_classes)
    print(f"Model created: {model.count_params():,} parameters\n")
    
    # Simple callbacks
    callbacks = [
        keras.callbacks.ModelCheckpoint(
            MODEL_PATH,
            save_best_only=False,
            verbose=1
        )
    ]
    
    # Calculate steps
    steps_per_epoch = max(1, num_train // BATCH_SIZE)
    validation_steps = (num_val // BATCH_SIZE) if validation_generator else None
    
    print("="*70)
    print("STARTING TRAINING...")
    print("="*70 + "\n")
    
    try:
        history = model.fit(
            train_generator,
            steps_per_epoch=steps_per_epoch,
            epochs=EPOCHS,
            validation_data=validation_generator,
            validation_steps=validation_steps,
            callbacks=callbacks,
            verbose=1
        )
        
        print("\n" + "="*70)
        print("✅ TRAINING COMPLETE!")
        print("="*70)
        print(f"\nModel saved to: {MODEL_PATH}")
        
        if history.history:
            final_acc = history.history['accuracy'][-1] if 'accuracy' in history.history else 0
            final_val_acc = history.history['val_accuracy'][-1] if 'val_accuracy' in history.history else 0
            print(f"\nTraining Accuracy: {final_acc*100:.1f}%")
            print(f"Validation Accuracy: {final_val_acc*100:.1f}%")
        
        print("\n✅ MODEL READY!")
        print("👉 Refresh your browser at http://localhost:5001")
        print("👉 Upload images to get predictions!")
        print("="*70 + "\n")
        
        return True
        
    except Exception as e:
        print(f"\n[ERROR] Training failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    train_ultra_fast()

