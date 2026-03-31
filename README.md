# DeepGuard Vision: Deepfake Detection System

A complete final-year CSE project for detecting deepfake images using Deep Learning (CNN) and OpenCV.

## 🌟 Features
- **Image Upload:** Supports JPG, PNG, and JPEG.
- **Face Detection:** Automatically crops faces using OpenCV Haar Cascades.
- **Real vs Fake Classification:** Uses a Convolutional Neural Network (CNN) built with TensorFlow/Keras.
- **Interactive UI:** Modern design with light/dark mode and responsive layouts.
- **AI Chatbot:** Built-in assistant to answer domain-specific questions.
- **Evaluation Metrics:** Visual representation of model accuracy and confusion matrix.

## 📁 Project Structure
- `app.py`: Main Flask application server.
- `model_trainer.py`: Educational script for training the model on datasets like Celeb-DF.
- `evaluate_model.py`: Script to generate evaluation metrics graphics.
- `generate_dummy_model.py`: Helper to create a demo model for initial testing.
- `models/`: Stores the face detector and trained h5 models.
- `static/`: Contains CSS, JS, and image assets.
- `templates/`: HTML templates for the frontend.

## 🛠️ Setup Instructions

### 1. Prerequisites
- Python 3.8 or higher.

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Initialize the Project
Run the following scripts to generate the demo model and metrics image:
```bash
python generate_dummy_model.py
python evaluate_model.py
```

### 4. Run the Application
```bash
python app.py
```
Open your browser and navigate to `http://127.0.0.1:5000`.

## 🧠 How it Works
1. **Input:** User uploads an image.
2. **Detection:** OpenCV's Haar Cascade detects the face region.
3. **Preprocessing:** The detected face is cropped, resized to 128x128 pixels, and normalized.
4. **Inference:** The processed face is passed through the CNN model.
5. **Output:** The model returns a probability score (0 to 1). A score > 0.5 is classified as "Deepfake", otherwise "Real".

## 📊 Training your own Model
To train the model on a real dataset:
1. Download a dataset (e.g., [Celeb-DF](https://github.com/yuezunli/celeb-deepfakeforensics)).
2. Organize it into `dataset/Real` and `dataset/Fake` folders.
3. Update the `DATAPATH` variable in `model_trainer.py`.
4. Run `python model_trainer.py`.

## 📄 Evaluation Metrics
Visit the `/metrics` route in the web interface to view the Accuracy curves and Confusion Matrix generated from the validation phase.

---
*Created as part of a CSE final year project demonstration.*
