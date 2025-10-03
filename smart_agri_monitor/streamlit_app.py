# streamlit_app.py - Smart Agricultural Monitoring System (Starter)
import streamlit as st
import pandas as pd
import time
from ai.crop_model_stub import predict_from_image

st.set_page_config(page_title='Smart Agri Monitor', layout='centered')
st.title('Smart Agricultural Monitoring System (Starter)')

st.header('Sensor Data (simulate or upload CSV)')
uploaded = st.file_uploader('Upload sensor CSV (timestamp, temp, humidity, soil_moisture)', type=['csv'])
if uploaded:
    df = pd.read_csv(uploaded)
    st.line_chart(df.set_index(df.columns[0]))
else:
    st.info('No CSV uploaded. Use scripts/simulate_iot.py to generate sample data or upload your own.')

st.header('Crop Disease Detection (upload image)')
img = st.file_uploader('Upload leaf image (jpg/png)', type=['jpg','jpeg','png'])
if img is not None:
    with open('temp_leaf.jpg','wb') as f:
        f.write(img.getbuffer())
    st.image('temp_leaf.jpg', caption='Uploaded image', use_column_width=True)
    if st.button('Predict'):
        res = predict_from_image('temp_leaf.jpg')
        st.success(f"Prediction: {res['label']} (confidence: {res['confidence']})")
        st.info('Replace ai/crop_model_stub.py with real model inference.')
st.markdown('---')
st.info('See RUN_INSTRUCTIONS.md and CHANGE_LOCATIONS.md for bilingual steps and edit locations.')
