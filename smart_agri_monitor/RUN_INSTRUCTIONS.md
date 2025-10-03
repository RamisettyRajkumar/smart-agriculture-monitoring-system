# Run instructions - Smart Agricultural Monitoring System
(Each step is written in English followed by Telugu on the next line)

1) Prepare Python environment
   - English: Create and activate a virtualenv:
     ```bash
     python3 -m venv venv
     source venv/bin/activate   # macOS/Linux
     venv\Scripts\activate    # Windows (PowerShell)
     ```
   - Telugu: virtualenv సృష్టించి యాక్టివేట్ చేయండి:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     venv\Scripts\activate
     ```

2) Install dependencies
   - English:
     ```bash
     pip install -r requirements.txt
     pip install streamlit
     ```
   - Telugu:
     ```bash
     పైప్ ఇన్స్టాల్ చేయండి: pip install -r requirements.txt
     ```

3) (Optional) Generate sample sensor CSV
   - English:
     ```bash
     python scripts/simulate_iot.py
     ```
   - Telugu:
     ```bash
     python scripts/simulate_iot.py
     ```

4) Run the Streamlit dashboard
   - English:
     ```bash
     streamlit run streamlit_app.py
     ```
   - Telugu:
     ```bash
     streamlit run streamlit_app.py
     ```

5) Edit points (where to change code)
   - English: Update `config.py` for MODEL_PATH or keys, replace `ai/crop_model_stub.py` with real inference.
   - Telugu: `config.py` లో MODEL_PATH సెట్ చేయండి, `ai/crop_model_stub.py` ను మీ మోడల్ ఇన్ఫరెన్స్ తో మార్చండి.
