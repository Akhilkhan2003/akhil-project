import os
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
from PIL import Image
import random
import time

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16 MB max

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# ---------------------------------------------------------
# Mock Detection & Analysis
# ---------------------------------------------------------

def process_image_lite(image_path):
    """
    Simulated deepfake detection using basic image properties.
    No OpenCV or TensorFlow required.
    """
    try:
        with Image.open(image_path) as img:
            # Simulate processing time
            time.sleep(0.5)
            
            # Use deterministic-ish random value based on image size/pixels
            seed = img.width + img.height
            random.seed(seed)
            
            prediction = random.random()
            is_fake = prediction > 0.5
            confidence = float(prediction) if is_fake else 1.0 - float(prediction)
            
            # Simulate a "Face Extraction" for UI visualization
            # We'll just use the original image since we are in Lite mode
            processed_path = image_path.replace('.', '_lite.')
            img.save(processed_path)
            
            rel_processed_path = processed_path.replace(os.sep, '/')
            
            return {
                "status": "success",
                "result": "Deepfake" if is_fake else "Real",
                "confidence": round(confidence * 100, 2),
                "processed_image_url": '/' + rel_processed_path,
                "is_mock": True
            }
    except Exception as e:
        return {"error": f"Failed to process image: {str(e)}"}

# ---------------------------------------------------------
# Chatbot Logic
# ---------------------------------------------------------
FAQ = {
    "what is a deepfake": "A deepfake is synthetic media in which a person in an existing image or video is replaced with someone else's likeness using artificial neural networks.",
    "how does this work": "This version uses a simulated analysis for speed. In the full version, a CNN model extracts facial features and predicts if manipulation is present.",
    "is this accurate": "This is a demonstration mode for rapid testing. Real models require massive training datasets to achieve high accuracy.",
    "who made this": "This is a final-year CSE project demonstration showcasing deep learning concepts."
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
    # Attempt to use a static metrics image if it exists
    metrics_img = '/static/images/metrics.png'
    if not os.path.exists('static/images/metrics.png'):
        metrics_img = None
    return render_template('metrics.html', metrics_img=metrics_img)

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
        
        try:
            results = process_image_lite(filepath)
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
    print("------------------------------------------------")
    print("        DEEPGUARD VISION - LITE MODE          ")
    print("------------------------------------------------")
    print("Running in low-resource demo mode.")
    print("Visit: http://127.0.0.1:5000")
    print("------------------------------------------------")
    app.run(debug=True, port=5000)
