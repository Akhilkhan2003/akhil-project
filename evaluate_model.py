import matplotlib.pyplot as plt
import numpy as np
import os
import seaborn as sns
from sklearn.metrics import confusion_matrix

def generate_demo_metrics():
    print("Generating demonstration evaluation metrics...")
    
    # Ensure static/images directory exists
    os.makedirs('static/images', exist_ok=True)
    
    # ---------------------------------------------------------
    # 1. Confusion Matrix
    # ---------------------------------------------------------
    # Simulating a highly accurate model (92% accuracy)
    # Total samples: 1000 (500 Real, 500 Deepfake)
    # True Negatives (Real predicted as Real): 460
    # False Positives (Real predicted as Deepfake): 40
    # False Negatives (Deepfake predicted as Real): 35
    # True Positives (Deepfake predicted as Deepfake): 465
    cm = np.array([[460, 40], [35, 465]])
    
    plt.figure(figsize=(12, 5))
    
    # Plot Confusion Matrix
    plt.subplot(1, 2, 1)
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=['Real', 'Deepfake'], yticklabels=['Real', 'Deepfake'])
    plt.title('Demo Confusion Matrix')
    plt.ylabel('Actual')
    plt.xlabel('Predicted')
    
    # ---------------------------------------------------------
    # 2. Training vs Validation Accuracy over Epochs
    # ---------------------------------------------------------
    # Simulating learning curve
    epochs = range(1, 21)
    train_acc = np.clip(0.6 + 0.35 * np.log(epochs) / np.log(20) + np.random.normal(0, 0.02, 20), 0, 1)
    val_acc = np.clip(0.55 + 0.33 * np.log(epochs) / np.log(20) + np.random.normal(0, 0.03, 20), 0, 1)
    
    plt.subplot(1, 2, 2)
    plt.plot(epochs, train_acc, 'b-', label='Training Accuracy', linewidth=2)
    plt.plot(epochs, val_acc, 'r--', label='Validation Accuracy', linewidth=2)
    plt.title('Training and Validation Accuracy')
    plt.xlabel('Epochs')
    plt.ylabel('Accuracy')
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.7)
    
    # Save the composite image
    plt.tight_layout()
    metrics_path = 'static/images/metrics.png'
    plt.savefig(metrics_path, dpi=300)
    plt.close()
    
    print(f"Metrics dashboard generated at {metrics_path}")

if __name__ == '__main__':
    generate_demo_metrics()
