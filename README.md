🌱 Smart Agriculture Monitoring System

An AI + IoT-powered smart agriculture system that helps farmers and researchers monitor crop health, detect diseases, analyze environmental data, and receive real-time alerts. The project integrates IoT sensors, AI-based disease detection, and a data analytics dashboard into one easy-to-use platform.


---

🚀 Features

IoT Sensor Simulation: Monitors temperature, humidity, soil moisture, and sends real-time updates.

Crop Disease Detection (CNN Placeholder): Detects possible crop diseases from uploaded images.

Data Analytics Dashboard: Visualizes live sensor data and historical trends.

Alerts & Notifications: Sends alerts when soil moisture or temperature cross thresholds.

Weather API Integration (optional): Fetches local weather data to enhance decision-making.

Database Storage: SQLite for storing sensor readings and analysis results.

Streamlit Cloud Ready: One-click deployment for demos and hackathons.



---

🛠 Tech Stack

Frontend: Streamlit (UI Dashboard)

IoT Simulation: Python-based sensor simulator

AI Integration: CNN placeholder for crop disease classification

Database: SQLite / Firebase (optional)

Deployment: Streamlit Cloud
⚙ How It Works

1. IoT simulator generates live sensor readings (temperature, humidity, soil moisture).


2. Data stored in SQLite DB and visualized on the Streamlit dashboard.


3. User uploads a crop image → AI model (placeholder CNN) predicts possible disease.


4. Alerts triggered if conditions are abnormal (e.g., low soil moisture).


5. Dashboard shows analytics and recommendations for farmers.




---

📖 Example Use Case

A farmer sets up IoT sensors for soil moisture and temperature.

The system shows a live dashboard of sensor readings.

Farmer uploads a leaf image → model detects possible crop disease.

If soil moisture < 30%, system sends “Irrigation Needed” alert.

Historical data helps optimize farming decisions.
