"""
Training script for crop disease detection model
This script trains a CNN model using a dataset organized in folders by disease class.
Dataset structure should be:
dataset/
  train/
    class1/
      image1.jpg
      image2.jpg
    class2/
      image1.jpg
  validation/
    class1/
    class2/
"""

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from tensorflow.keras.preprocessing.image import ImageDataGenerator
import os
import numpy as np

# Configuration
DATASET_DIR = 'dataset'
TRAIN_DIR = os.path.join(DATASET_DIR, 'train')
VALIDATION_DIR = os.path.join(DATASET_DIR, 'validation')
MODEL_DIR = 'models'
MODEL_PATH = os.path.join(MODEL_DIR, 'crop_disease_model.h5')

IMG_SIZE = 224
BATCH_SIZE = 16  # Reduced to handle memory better and skip corrupted images faster
EPOCHS = 5  # Further reduced for faster completion - can train more later if needed
NUM_CLASSES = 38  # Update based on your dataset

def create_model(num_classes):
    """Create a CNN model for crop disease classification"""
    model = keras.Sequential([
        # Data augmentation
        layers.RandomFlip("horizontal", input_shape=(IMG_SIZE, IMG_SIZE, 3)),
        layers.RandomRotation(0.1),
        layers.RandomZoom(0.1),
        
        # Base model - MobileNetV2 (pre-trained for transfer learning)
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
    
    # Freeze base model initially for transfer learning
    model.layers[2].trainable = False
    
    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=0.001),
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    
    return model

def get_num_classes():
    """Get number of classes from dataset structure"""
    if os.path.exists(TRAIN_DIR):
        classes = [d for d in os.listdir(TRAIN_DIR) 
                  if os.path.isdir(os.path.join(TRAIN_DIR, d))]
        return len(classes)
    return NUM_CLASSES

def train_model():
    """Train the model"""
    print("Starting model training...")
    
    # Create model directory
    os.makedirs(MODEL_DIR, exist_ok=True)
    
    # Check if dataset exists
    if not os.path.exists(TRAIN_DIR):
        print(f"Error: Training directory '{TRAIN_DIR}' not found!")
        print("\nPlease organize your dataset as follows:")
        print("dataset/")
        print("  train/")
        print("    class1/")
        print("      image1.jpg")
        print("      image2.jpg")
        print("    class2/")
        print("      ...")
        print("  validation/")
        print("    class1/")
        print("    class2/")
        print("      ...")
        return
    
    # Get number of classes
    num_classes = get_num_classes()
    print(f"Number of classes: {num_classes}")
    
    # Data augmentation for training
    # Add validation_split and set validate_filenames to handle corrupted images
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        horizontal_flip=True,
        zoom_range=0.2,
        fill_mode='nearest',
        validation_split=0.0  # Not using validation split here
    )
    
    # Only rescaling for validation
    validation_datagen = ImageDataGenerator(
        rescale=1./255
    )
    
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
    model = create_model(num_classes)
    model.summary()
    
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
        keras.callbacks.EarlyStopping(
            monitor='val_accuracy' if validation_generator else 'accuracy',
            patience=5,
            restore_best_weights=True
        )
    ]
    
    # Train model
    steps_per_epoch = train_generator.samples // BATCH_SIZE
    validation_steps = validation_generator.samples // BATCH_SIZE if validation_generator else None
    
    history = model.fit(
        train_generator,
        steps_per_epoch=steps_per_epoch,
        epochs=EPOCHS,
        validation_data=validation_generator,
        validation_steps=validation_steps,
        callbacks=callbacks,
        verbose=1
    )
    
    print(f"\nModel saved to {MODEL_PATH}")
    print("Training completed!")

if __name__ == '__main__':
    train_model()

