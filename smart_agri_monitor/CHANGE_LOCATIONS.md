# Where to change things (exact file + line hints) - Smart Agri

1. Model path / API keys
   - File: `config.py` (set OPENAI_API_KEY if using LLM features; set MODEL_PATH to your trained model path)
2. Crop model inference
   - File: `ai/crop_model_stub.py` - replace `predict_from_image` with real model inference using TensorFlow/Keras or PyTorch.
3. Sensor data
   - File: `scripts/simulate_iot.py` or replace with your real IoT ingestion pipeline.
4. UI copy & layout
   - File: `streamlit_app.py` - change headings, add controls, or connect to SMS/WhatsApp APIs for alerts.
