"""
Fast training mode - trains quickly while still using most of the data
"""

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from tensorflow.keras.preprocessing.image import ImageDataGenerator
import os

# Configuration - Optimized for speed
DATASET_DIR = 'dataset'
TRAIN_DIR = os.path.join(DATASET_DIR, 'train')
VALIDATION_DIR = os.path.join(DATASET_DIR, 'validation')
MODEL_DIR = 'models'
MODEL_PATH = os.path.join(MODEL_DIR, 'crop_disease_model.h5')

IMG_SIZE = 224
BATCH_SIZE = 32  # Larger batch = faster training
EPOCHS = 5  # Fewer epochs = faster completion

def create_model(num_classes):
    """Create a CNN model"""
    model = keras.Sequential([
        # Minimal data augmentation for speed
        layers.RandomFlip("horizontal", input_shape=(IMG_SIZE, IMG_SIZE, 3)),
        
        # Base model - MobileNetV2
        keras.applications.MobileNetV2(
            weights='imagenet',
            include_top=False,
            input_shape=(IMG_SIZE, IMG_SIZE, 3)
        ),
        
        # Global average pooling
        layers.GlobalAveragePooling2D(),
        
        # Simpler dense layers for speed
        layers.Dense(128, activation='relu'),
        layers.Dropout(0.5),
        
        # Output layer
        layers.Dense(num_classes, activation='softmax')
    ])
    
    # Freeze base model initially
    model.layers[1].trainable = False
    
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

def train_fast():
    """Fast training on full dataset"""
    print("\n" + "="*70)
    print("FAST TRAINING MODE - Optimized for Speed")
    print("="*70 + "\n")
    
    os.makedirs(MODEL_DIR, exist_ok=True)
    
    if not os.path.exists(TRAIN_DIR):
        print(f"Error: Training directory '{TRAIN_DIR}' not found!")
        return False
    
    num_classes = get_num_classes()
    print(f"Number of classes: {num_classes}")
    
    # Minimal data augmentation for speed
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        horizontal_flip=True  # Only basic augmentation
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
    
    # Show dataset info
    num_train = train_generator.samples
    num_val = validation_generator.samples if validation_generator else 0
    
    print(f"\nDataset Statistics:")
    print(f"  Training images: {num_train:,}")
    print(f"  Validation images: {num_val:,}")
    print(f"  Classes: {num_classes}")
    
    # Calculate steps
    steps_per_epoch = num_train // BATCH_SIZE
    validation_steps = (num_val // BATCH_SIZE) if validation_generator else None
    
    print(f"\nFast Training Configuration:")
    print(f"  Epochs: {EPOCHS} (reduced for speed)")
    print(f"  Batch size: {BATCH_SIZE} (increased for speed)")
    print(f"  Steps per epoch: {steps_per_epoch}")
    print(f"  Validation steps: {validation_steps}")
    print(f"\nEstimated time: ~30-60 minutes (much faster!)\n")
    
    # Create model
    print("Creating model...")
    model = create_model(num_classes)
    
    # Callbacks - simpler for speed
    callbacks = [
        keras.callbacks.ModelCheckpoint(
            MODEL_PATH,
            save_best_only=False,  # Save every epoch for faster access
            monitor='val_accuracy' if validation_generator else 'accuracy',
            verbose=1,
            save_freq='epoch'
        ),
        keras.callbacks.ReduceLROnPlateau(
            monitor='val_loss' if validation_generator else 'loss',
            factor=0.5,
            patience=2,
            min_lr=0.0001,
            verbose=1
        )
    ]
    
    # Train model
    print("\n" + "="*70)
    print("STARTING FAST TRAINING")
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
        print("✅ FAST TRAINING COMPLETE!")
        print("="*70)
        print(f"\nModel saved to: {MODEL_PATH}")
        
        # Show final metrics
        if history.history:
            final_acc = history.history['accuracy'][-1] if 'accuracy' in history.history else 0
            final_val_acc = history.history['val_accuracy'][-1] if 'val_accuracy' in history.history else 0
            print(f"\nFinal Training Accuracy: {final_acc*100:.2f}%")
            print(f"Final Validation Accuracy: {final_val_acc*100:.2f}%")
        
        print("\n✅ Your web app is now ready at: http://localhost:5001")
        print("   Just refresh your browser and upload images!")
        print("="*70 + "\n")
        
        return True
        
    except Exception as e:
        print(f"\n[ERROR] Training failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    train_fast()

