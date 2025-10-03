# config.py - set API keys or paths here
import os

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
MODEL_PATH = os.getenv('MODEL_PATH', 'models/crop_model.h5')  # place your model here
