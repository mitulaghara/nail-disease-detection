"""
TensorFlow/Keras Training Script for Nail Disease Detection
Dataset: Kaggle Nail Disease Detection Dataset (3,835 images)
Target Classes: Healthy Nail, Blue Finger, Clubbing, Pitting, Onychogryphosis, Acral Lentiginous Melanoma
Models: MobileNetV3, EfficientNetB0, ResNet50
"""

import os
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV3Large, EfficientNetB0, ResNet50
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout
from tensorflow.keras.models import Model
from tensorflow.keras.optimizers import Adam

# Config
IMG_SIZE = (224, 224)
BATCH_SIZE = 32
NUM_CLASSES = 6
EPOCHS = 10
DATASET_DIR = "./dataset/data"  # Path to Kaggle Dataset (contains train/ & validation/)

def build_transfer_model(architecture="mobilenetv3"):
    if architecture == "mobilenetv3":
        base_model = MobileNetV3Large(weights='imagenet', include_top=False, input_shape=(224, 224, 3))
    elif architecture == "efficientnetb0":
        base_model = EfficientNetB0(weights='imagenet', include_top=False, input_shape=(224, 224, 3))
    elif architecture == "resnet50":
        base_model = ResNet50(weights='imagenet', include_top=False, input_shape=(224, 224, 3))
    else:
        raise ValueError("Unsupported architecture")

    # Freeze base model layers
    base_model.trainable = False

    # Classification Head
    x = base_model.output
    x = GlobalAveragePooling2D()(x)
    x = Dropout(0.3)(x)
    x = Dense(256, activation='relu')(x)
    predictions = Dense(NUM_CLASSES, activation='softmax')(x)

    model = Model(inputs=base_model.input, outputs=predictions)
    model.compile(optimizer=Adam(learning_rate=0.001),
                  loss='categorical_crossentropy',
                  metrics=['accuracy'])
    return model

def train():
    train_path = os.path.join(DATASET_DIR, "train")
    val_path = os.path.join(DATASET_DIR, "validation")

    if not os.path.exists(train_path):
        train_path = DATASET_DIR

    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        horizontal_flip=True,
        fill_mode='nearest'
    )

    val_datagen = ImageDataGenerator(rescale=1./255)

    print(f"Loading training data from: {train_path}")
    train_generator = train_datagen.flow_from_directory(
        train_path,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical'
    )

    val_generator = None
    if os.path.exists(val_path):
        print(f"Loading validation data from: {val_path}")
        val_generator = val_datagen.flow_from_directory(
            val_path,
            target_size=IMG_SIZE,
            batch_size=BATCH_SIZE,
            class_mode='categorical'
        )

    model = build_transfer_model(architecture="mobilenetv3")
    model.summary()

    print(f"\nClasses detected: {train_generator.class_indices}")

    if val_generator:
        history = model.fit(
            train_generator,
            epochs=EPOCHS,
            validation_data=val_generator
        )
    else:
        history = model.fit(
            train_generator,
            epochs=EPOCHS
        )

    model.save("nail_disease_mobilenetv3.h5")
    print("Model saved to nail_disease_mobilenetv3.h5")
    return model

if __name__ == "__main__":
    print("Initializing Transfer Learning Training Pipeline...")
    train()
