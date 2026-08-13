import streamlit as st
import pickle
import numpy as np

# Title
st.title("Heart Disease Prediction System ❤️")
st.write("Patient Data Enter Karein:")

# Saved Model Load Karein
@st.cache_resource
def load_files():
    with open('best_model.pkl', 'rb') as f:
        model = pickle.load(f)
    return model

model = load_files()

# User Inputs (Dataset Columns ke according)
age = st.number_input("Age", min_value=1, max_value=120, value=50)
resting_bp = st.number_input("Resting BP", min_value=50, max_value=250, value=120)
cholesterol = st.number_input("Cholesterol", min_value=50, max_value=600, value=200)
fasting_bs = st.selectbox("Fasting BS (>120 mg/dl)", [0, 1])
max_hr = st.number_input("Max Heart Rate", min_value=60, max_value=220, value=150)
oldpeak = st.number_input("Oldpeak", min_value=-3.0, max_value=10.0, value=1.0)

sex_m = st.selectbox("Sex (Male=1, Female=0)", [1, 0])
cp_ata = st.selectbox("Chest Pain: ATA (1/0)", [0, 1])
cp_nap = st.selectbox("Chest Pain: NAP (1/0)", [0, 1])
cp_ta = st.selectbox("Chest Pain: TA (1/0)", [0, 1])
ecg_normal = st.selectbox("ECG: Normal (1/0)", [1, 0])
ecg_st = st.selectbox("ECG: ST (1/0)", [0, 1])
ex_angina = st.selectbox("Exercise Angina (1/0)", [0, 1])
st_flat = st.selectbox("ST Slope: Flat (1/0)", [0, 1])
st_up = st.selectbox("ST Slope: Up (1/0)", [1, 0])

# Predict Button
if st.button("Predict Result"):
    input_features = np.array([[
        age, resting_bp, cholesterol, fasting_bs, max_hr, oldpeak,
        sex_m, cp_ata, cp_nap, cp_ta, ecg_normal, ecg_st,
        ex_angina, st_flat, st_up
    ]])
    
    prediction = model.predict(input_features)
    
    if prediction[0] == 1:
        st.error("⚠️ Result: Heart Disease Risk Detected")
    else:
        st.success("✅ Result: Normal (No Heart Disease)")
