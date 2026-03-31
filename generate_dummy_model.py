try:
    import tensorflow as tf
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
    HAS_TF = True
except ImportError:
    HAS_TF = False
import os

def create_and_save_demo_model(save_path='models/df_detector.h5'):
    if not HAS_TF:
        print("INFO: TensorFlow not found. Skipping dummy model generation.")
        print("The app will automatically use 'Mock Mode' for predictions.")
        return

    print("Creating a completely untrained, lightweight CNN strictly for demonstration purposes...")
    
    # Simple CNN Architecture
    model = Sequential([
        Conv2D(32, (3, 3), activation='relu', input_shape=(128, 128, 3)),
        MaxPooling2D(2, 2),
        Conv2D(64, (3, 3), activation='relu'),
        MaxPooling2D(2, 2),
        Flatten(),
        Dense(64, activation='relu'),
        Dropout(0.5),
        Dense(1, activation='sigmoid') # 0: Real, 1: Fake
    ])
    
    model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
    
    # Ensure models directory exists
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    
    model.save(save_path)
    print(f"Demo model saved to: {save_path}")
    print("WARNING: This model is untrained. Predictions will be random!")

if __name__ == '__main__':
    create_and_save_demo_model()
