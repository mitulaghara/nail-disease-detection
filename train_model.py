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
DATASET_DIR = "./dataset"  # Path to Kaggle Dataset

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

if __name__ == "__main__":
    print("Initializing Transfer Learning Training Pipeline...")
    model = build_transfer_model(architecture="mobilenetv3")
    model.summary()
    print("Training script ready for Kaggle dataset execution.")
