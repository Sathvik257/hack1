"""
Quick training script - trains on subset first, then full dataset
This ensures we get a working model faster
"""

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from tensorflow.keras.preprocessing.image import ImageDataGenerator
import os
import numpy as np
from PIL import Image
import io

# Configuration
DATASET_DIR = 'dataset'
TRAIN_DIR = os.path.join(DATASET_DIR, 'train')
VALIDATION_DIR = os.path.join(DATASET_DIR, 'validation')
MODEL_DIR = 'models'
MODEL_PATH = os.path.join(MODEL_DIR, 'crop_disease_model.h5')
QUICK_MODEL_PATH = os.path.join(MODEL_DIR, 'crop_disease_model_quick.h5')

IMG_SIZE = 224
BATCH_SIZE = 16
EPOCHS_QUICK = 10  # Train on full data with more epochs for better accuracy
EPOCHS_FULL = 15   # Full training later (if needed)

def validate_image(path):
    """Validate if image can be loaded"""
    try:
        with Image.open(path) as img:
            img.verify()
        return True
    except:
        return False

# Use standard generator with error handling in training loop
# We'll catch errors during training instead

def create_model(num_classes):
    """Create a CNN model"""
    model = keras.Sequential([
        # Data augmentation
        layers.RandomFlip("horizontal", input_shape=(IMG_SIZE, IMG_SIZE, 3)),
        layers.RandomRotation(0.1),
        layers.RandomZoom(0.1),
        
        # Base model
        keras.applications.MobileNetV2(
            weights='imagenet',
            include_top=False,
            input_shape=(IMG_SIZE, IMG_SIZE, 3)
        ),
        
        # Global average pooling
        layers.GlobalAveragePooling2D(),
        
        # Dense layers
        layers.Dense(128, activation='relu'),
        layers.Dropout(0.5),
        layers.Dense(64, activation='relu'),
        layers.Dropout(0.3),
        
        # Output layer
        layers.Dense(num_classes, activation='softmax')
    ])
    
    # Freeze base model initially
    model.layers[3].trainable = False
    
    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=0.001),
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

def train_quick():
    """Quick training on subset"""
    print("\n" + "="*70)
    print("QUICK TRAINING MODE - Building initial working model")
    print("="*70 + "\n")
    
    os.makedirs(MODEL_DIR, exist_ok=True)
    
    if not os.path.exists(TRAIN_DIR):
        print(f"Error: Training directory '{TRAIN_DIR}' not found!")
        return False
    
    num_classes = get_num_classes()
    print(f"Number of classes: {num_classes}")
    
    # Data generators
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        horizontal_flip=True,
        zoom_range=0.2,
        fill_mode='nearest'
    )
    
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
    
    # Create model
    print("\nCreating model...")
    model = create_model(num_classes)
    model.summary()
    
    # Callbacks
    callbacks = [
        keras.callbacks.ModelCheckpoint(
            QUICK_MODEL_PATH,
            save_best_only=True,
            monitor='val_accuracy' if validation_generator else 'accuracy',
            verbose=1,
            save_freq='epoch'
        ),
        keras.callbacks.ReduceLROnPlateau(
            monitor='val_loss' if validation_generator else 'loss',
            factor=0.2,
            patience=2,
            min_lr=0.0001,
            verbose=1
        ),
    ]
    
    # Train on ALL data (full dataset)
    # Get number of samples safely
    num_train_samples = train_generator.samples if hasattr(train_generator, 'samples') else len(train_generator.filenames)
    steps_per_epoch = num_train_samples // BATCH_SIZE  # Use all data, not limited
    
    if validation_generator:
        num_val_samples = validation_generator.samples if hasattr(validation_generator, 'samples') else len(validation_generator.filenames)
        validation_steps = num_val_samples // BATCH_SIZE
    else:
        validation_steps = None
    
    print(f"\n[FULL DATA MODE] Training on ALL {num_train_samples} training images")
    print(f"Training for {EPOCHS_QUICK} epochs with {steps_per_epoch} steps per epoch...")
    print(f"Validation: {num_val_samples} images, {validation_steps} steps")
    print("This will create a comprehensive model (~1-2 hours)\n")
    
    try:
        # Wrap training to handle corrupted images
        class SafeFit:
            def __init__(self, generator, steps):
                self.generator = generator
                self.steps = steps
                self.skipped = 0
            
            def __iter__(self):
                step = 0
                while step < self.steps:
                    try:
                        batch = next(self.generator)
                        step += 1
                        yield batch
                    except (OSError, IOError, Exception) as e:
                        if self.skipped % 10 == 0:  # Print every 10th skip
                            print(f"  [SKIP] Corrupted image (total skipped: {self.skipped + 1})")
                        self.skipped += 1
                        continue
        
        # Use standard fit with error handling
        history = model.fit(
            train_generator,
            steps_per_epoch=steps_per_epoch,
            epochs=EPOCHS_QUICK,
            validation_data=validation_generator,
            validation_steps=validation_steps,
            callbacks=callbacks,
            verbose=1
        )
        
        # Copy quick model to main model path
        if os.path.exists(QUICK_MODEL_PATH):
            import shutil
            shutil.copy(QUICK_MODEL_PATH, MODEL_PATH)
            print(f"\n[SUCCESS] Quick model saved to {MODEL_PATH}")
            print("This model is now available for testing in the web app!")
            print("You can continue full training later if needed.")
            return True
    except Exception as e:
        print(f"\n[ERROR] Training failed: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return False

def train_full():
    """Full training"""
    print("\n" + "="*70)
    print("FULL TRAINING MODE")
    print("="*70 + "\n")
    
    if not os.path.exists(QUICK_MODEL_PATH):
        print("[INFO] Quick model not found. Running quick training first...")
        if not train_quick():
            return False
    
    # Load quick model as starting point
    print("[INFO] Loading quick model as starting point...")
    model = keras.models.load_model(QUICK_MODEL_PATH)
    
    # Unfreeze more layers for fine-tuning
    model.layers[3].trainable = True
    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=0.0001),
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    
    # Full training generators
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        horizontal_flip=True,
        zoom_range=0.2,
        fill_mode='nearest'
    )
    
    validation_datagen = ImageDataGenerator(rescale=1./255)
    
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
    
    # Callbacks
    callbacks = [
        keras.callbacks.ModelCheckpoint(
            MODEL_PATH,
            save_best_only=True,
            monitor='val_accuracy' if validation_generator else 'accuracy',
            verbose=1
        ),
        keras.callbacks.ReduceLROnPlateau(
            monitor='val_loss' if validation_generator else 'loss',
            factor=0.2,
            patience=3,
            min_lr=0.0001
        ),
    ]
    
    steps_per_epoch = train_generator.samples // BATCH_SIZE
    validation_steps = validation_generator.samples // BATCH_SIZE if validation_generator else None
    
    print(f"\n[FULL MODE] Training for {EPOCHS_FULL} more epochs...")
    
    history = model.fit(
        train_generator,
        steps_per_epoch=steps_per_epoch,
        epochs=EPOCHS_FULL,
        validation_data=validation_generator,
        validation_steps=validation_steps,
        callbacks=callbacks,
        verbose=1
    )
    
    print(f"\n[SUCCESS] Full model saved to {MODEL_PATH}")
    return True

if __name__ == '__main__':
    import sys
    
    mode = sys.argv[1] if len(sys.argv) > 1 else 'quick'
    
    if mode == 'quick':
        train_quick()
    elif mode == 'full':
        train_full()
    else:
        print("Usage: python quick_train.py [quick|full]")
        print("  quick: Fast training for working model (~30-60 min)")
        print("  full: Complete training after quick model")

