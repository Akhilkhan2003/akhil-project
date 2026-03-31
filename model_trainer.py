import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout

# ---------------------------------------------------------
# Educational Script for Face Image Classification
# (Real vs. Fake Faces) Training Script
# ---------------------------------------------------------

# Hyperparameters
IMG_HEIGHT = 128
IMG_WIDTH = 128
BATCH_SIZE = 32
EPOCHS = 20
DATAPATH = 'dataset/' # User should replace this with the path to FaceForensics++ or Celeb-DF

def build_model():
    """
    Builds a simple Convolutional Neural Network (CNN) architecture.
    For production, consider Transfer Learning (VGG16, ResNet50, MobileNetV2).
    """
    model = Sequential([
        # Block 1
        Conv2D(32, (3, 3), activation='relu', input_shape=(IMG_HEIGHT, IMG_WIDTH, 3)),
        MaxPooling2D(2, 2),
        
        # Block 2
        Conv2D(64, (3, 3), activation='relu'),
        MaxPooling2D(2, 2),
        
        # Block 3
        Conv2D(128, (3, 3), activation='relu'),
        MaxPooling2D(2, 2),
        
        # Flattening and Dense Layers
        Flatten(),
        Dense(128, activation='relu'),
        Dropout(0.5), # Regularization to prevent overfitting
        Dense(1, activation='sigmoid') # Binary classification
    ])
    
    model.compile(optimizer='adam',
                  loss='binary_crossentropy',
                  metrics=['accuracy'])
    return model

def train_model():
    print("Setting up Data Generators...")
    
    # 1. Image Augmentation
    # Augmentation helps the model generalize better to unseen images.
    train_datagen = ImageDataGenerator(
        rescale=1./255,           # Normalize pixel values
        rotation_range=20,        # Randomly rotate images
        width_shift_range=0.2,    # Randomly shift horizontally
        height_shift_range=0.2,   # Randomly shift vertically
        shear_range=0.2,          # Shearing
        zoom_range=0.2,           # Randomly zoom in
        horizontal_flip=True,      # Randomly flip images
        validation_split=0.2      # 20% data for validation
    )
    
    # Validation data generator shouldn't augment, only rescale
    val_datagen = ImageDataGenerator(rescale=1./255, validation_split=0.2)

    try:
        print("Loading Training Dataset...")
        train_generator = train_datagen.flow_from_directory(
            DATAPATH,
            target_size=(IMG_HEIGHT, IMG_WIDTH),
            batch_size=BATCH_SIZE,
            class_mode='binary',
            subset='training'
        )

        print("Loading Validation Dataset...")
        validation_generator = val_datagen.flow_from_directory(
            DATAPATH,
            target_size=(IMG_HEIGHT, IMG_WIDTH),
            batch_size=BATCH_SIZE,
            class_mode='binary',
            subset='validation'
        )
    except FileNotFoundError:
         print(f"Error: Dataset not found at {DATAPATH}.")
         print("Please download a dataset like Celeb-DF, organize it into 'Real' and 'Fake' folders inside the dataset/ directory and re-run.")
         return

    model = build_model()
    model.summary()
    
    print("Starting Training...")
    history = model.fit(
        train_generator,
        epochs=EPOCHS,
        validation_data=validation_generator
    )
    
    # Save the trained model parameters
    model.save('models/df_detector_real_trained.h5')
    print("Model Training Complete! Saved to models/df_detector_real_trained.h5")

if __name__ == '__main__':
    train_model()
