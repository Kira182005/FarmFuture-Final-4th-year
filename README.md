FarmFuture is an AI-powered agricultural support platform designed to help farmers identify rice leaf diseases using Deep Learning and computer vision.

The project uses a MobileNetV2-based image classification model integrated with a Flask web application to detect rice leaf diseases and provide prediction results.
- Detect rice leaf diseases using AI and Deep Learning.
- Provide image-based disease classification.
- Support farmers through a simple web-based interface.
- Explore digital agricultural support through additional platform modules.
- Upload a rice leaf image through the web application.
- Analyze the image using a trained MobileNetV2 model.
- Predict the disease category.
- Display prediction confidence.
The platform also includes demonstration interfaces for:
- Sensors
- Agricultural Videos
- Farmer Community
Note: These additional modules are UI demonstrations and are not yet connected to validated real-time sensor systems or production services.
Model: MobileNetV2 (Transfer Learning)

Disease Categories:
1. Bacterial Leaf Blight
2. Brown Spot
3. Leaf Smut
Model Architecture:
- Pretrained MobileNetV2
- Global Average Pooling
- Batch Normalization
- Dense Layer (128 neurons, ReLU)
- Dropout
- Softmax Output Layer
Training Configuration:
- Image Size: 224 × 224
- Optimizer: Adam
- Data Augmentation
- Fine-tuning and Early Stopping
Dataset: 3,080 rice leaf images

Validation Accuracy: 93.83%
Category	Technologies
Programming	Python
Deep Learning	TensorFlow, Keras
Model	MobileNetV2
Backend	Flask
Image Processing	OpenCV
Frontend	HTML, CSS, JavaScript
Development	VS Code, Google Colab
1. User uploads a rice leaf image.
2. Flask receives the uploaded image.
3. Image preprocessing resizes it to 224 × 224 pixels.
4. MobileNetV2 analyzes the image.
5. The model predicts one of the three disease classes.
6. The application displays the prediction and confidence score.
- Python 3.10 or compatible environment
- pip
- Git
```
git clone https://github.com/Kira182005/FarmFuture-Final-4th-year.git
```
```
cd FarmFuture-Final-4th-year
```
```
pip install tensorflow flask flask-cors numpy opencv-python pillow
```
```
python app.py
```
Open your browser and visit:
```
http://127.0.0.1:5000
```
Make sure the trained model file is available at the path expected by app.py before running the application.
The MobileNetV2 model achieved 93.83% validation accuracy on the expanded rice leaf disease dataset.

The trained model was integrated with a Flask backend for image-based disease prediction.

Note: This is validation accuracy, not a guarantee of real-world field accuracy.
- Real-time soil sensor integration.
- Weather-based crop recommendations.
- Regional-language agricultural assistance.
- Cloud-based farmer data management.
- Mobile application development.
K. KiranDharshan

B.E. Computer Science and Engineering (Artificial Intelligence and Machine Learning)

Sri Sairam Engineering College

Project: FarmFuture – AI-Based Agricultural Support Platform
