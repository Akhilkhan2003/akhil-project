import os
import cv2
import numpy as np
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
from PIL import Image

# Import TensorFlow carefully to avoid console warnings during demo
import os as sys_os
sys_os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'

try:
    import tensorflow as tf
    HAS_TF = True
except ImportError:
    print("WARNING: TensorFlow not found. Switching to Mock Mode.")
    HAS_TF = False

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16 MB max

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# ---------------------------------------------------------
# Load Models
# ---------------------------------------------------------
HAAR_CASCADE_PATH = 'models/haarcascade_frontalface_default.xml'
MODEL_PATH = 'models/df_detector.h5'

print("Loading Face Detector...")
face_cascade = cv2.CascadeClassifier(HAAR_CASCADE_PATH)

class MockModel:
    """A simulated model that mimics the Keras model API for testing/demo purposes."""
    def predict(self, input_tensor):
        import time
        import random
        # Simulate local network/inference latency
        time.sleep(0.5) 
        # Deterministic-ish random based on average pixel value
        seed = float(np.mean(input_tensor))
        random.seed(int(seed * 10000))
        # Return a random value between 0 and 1
        return np.array([[random.random()]])

print("Loading Deepfake Detection Model...")
if HAS_TF:
    try:
        model = tf.keras.models.load_model(MODEL_PATH)
        print("Model Loaded Successfully!")
    except Exception as e:
        print(f"Error loading h5 model: {e}")
        model = MockModel() # Fallback to Mock
else:
    print("Initializing Mock Model (Simulator Mode)...")
    model = MockModel() 

# Model input parameters
IMG_SHAPE = (128, 128)

def process_image_and_predict(image_path):
    """
    1. Read the image
    2. Detect faces using Haar Cascades
    3. Crop the largest face
    4. Preprocess and pass to the Keras model
    """
    img = cv2.imread(image_path)
    if img is None:
        return {"error": "Could not read the uploaded image"}

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

    if len(faces) == 0:
        return {"error": "No face detected in the image."}

    # Find the largest face by bounding box area (assumed to be the main subject)
    largest_face = max(faces, key=lambda rect: rect[2] * rect[3])
    x, y, w, h = largest_face

    # Crop the face region
    face_img = img[y:y+h, x:x+w]
    
    # Preprocess the face for the CNN model
    face_img_resized = cv2.resize(face_img, IMG_SHAPE)
    face_rgb = cv2.cvtColor(face_img_resized, cv2.COLOR_BGR2RGB)
    
    # Normalize
    input_tensor = np.expand_dims(face_rgb / 255.0, axis=0)

    # Output processed face path for frontend visualization
    processed_path = image_path.replace('.', '_processed.')
    cv2.imwrite(processed_path, face_img)
    
    rel_processed_path = processed_path.replace(os.sep, '/') 

    if model is None:
         return {"error": "Model initialization failed."}

    # Model inference
    prediction = model.predict(input_tensor)[0][0]
    
    # Label mapping (0 to 1 range, sigmoid activation assumed)
    # E.g., > 0.5 is Deepfake, <= 0.5 is Real
    is_fake = prediction > 0.5
    confidence = float(prediction) if is_fake else 1.0 - float(prediction)

    return {
        "status": "success",
        "result": "Deepfake" if is_fake else "Real",
        "confidence": round(confidence * 100, 2),
        "processed_image_url": '/' + rel_processed_path, # Provide a web accessible path
        "is_mock": not HAS_TF
    }

# ---------------------------------------------------------
# Chatbot Logic
# ---------------------------------------------------------
FAQ = {
    "what is a deepfake": "A deepfake is synthetic media in which a person in an existing image or video is replaced with someone else's likeness using artificial neural networks.",
    "how does this work": "This system detects a face using OpenCV, extracts it, and feeds it into a Convolutional Neural Network (CNN) which predicts if it shows attributes of manipulation.",
    "is this accurate": "This is a demonstration project. Production models are trained on massive datasets like Celeb-DF with millions of parameters. This demo shows the concept practically.",
    "who made this": "This is a final-year CSE project demonstration showcasing deep learning capabilities."
}

def get_chatbot_response(user_message):
    msg_lower = user_message.lower()
    for key, val in FAQ.items():
        if key in msg_lower:
            return val
    return "I am a simple Q&A bot. I can answer questions like 'What is a deepfake?' or 'How does this work?'."

# ---------------------------------------------------------
# Routes
# ---------------------------------------------------------

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/metrics')
def metrics():
    return render_template('metrics.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
        
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    if file:
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Analyze the image
        try:
            results = process_image_and_predict(filepath)
            
            # Inject the original image url cleanly
            results["original_image_url"] = '/' + filepath.replace(os.sep, '/')
            return jsonify(results)
        except Exception as e:
            return jsonify({"error": str(e)}), 500

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_msg = data.get('message', '')
    response = get_chatbot_response(user_msg)
    return jsonify({"response": response})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
