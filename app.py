from flask import Flask, request, jsonify
from flask_cors import CORS
import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
from PIL import Image

# Create Flask app
app = Flask(__name__)

# Allow requests from your frontend
CORS(app, origins=["http://localhost:8081"])

# Load the trained model
model = tf.keras.layers.TFSMLayer(
    r"C:\Users\KiranDharshan K\OneDrive\Desktop\FarmFuture_Backend\crop_disease_saved_model",
    call_endpoint="serve"
)
# Replace these with your actual class names
CLASS_NAMES = ["Bacterial leaf blight", "Brown spot", "Leaf smut"]

IMG_HEIGHT = 224
IMG_WIDTH = 224

@app.route("/predict", methods=["POST"])
def predict():
    # Check if file is uploaded
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]

    # Open and process the image
    img = Image.open(file).convert("RGB")
    img = img.resize((IMG_HEIGHT, IMG_WIDTH))

    img_array = image.img_to_array(img)
    img_array = preprocess_input(img_array)
    img_array = np.expand_dims(img_array, axis=0)

    # Make prediction
    prediction = model.predict(img_array)
    predicted_class = np.argmax(prediction)
    confidence = float(prediction[0][predicted_class])

    # Apply threshold
    if confidence < 0.60:
        label = "Unknown Data"
    else:
        label = CLASS_NAMES[predicted_class]

    # Return result as JSON
    return jsonify({
        "prediction": label,
        "confidence": round(confidence * 100, 2)
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)