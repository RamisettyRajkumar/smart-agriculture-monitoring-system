# crop_model_stub.py - placeholder for crop disease prediction
import random

def predict_from_image(image_path):
    """Return a fake prediction. Replace with real model inference (Keras/TensorFlow/PyTorch)."""
    labels = ['Healthy', 'Blight', 'Mildew', 'Rust']
    return {
        'label': random.choice(labels),
        'confidence': round(random.uniform(0.6, 0.99), 2)
    }
