import numpy as np
import pickle
import streamlit as st

# Title
st.title("Heart Disease Prediction System ❤️")
st.write("Patient ki health details enter karke Heart Risk check karein:")


# Saved Model Load Karein
@st.cache_resource
def load_model():
  with open("best_model.pkl", "rb") as f:
    return pickle.load(f)


model = load_model()

# 1. Simple Numeric Inputs
age = st.number_input("Age (Umar)", min_value=1, max_value=120, value=45)
resting_bp = st.number_input(
    "Resting Blood Pressure (mm Hg)", min_value=50, max_value=250, value=120
)
cholesterol = st.number_input(
    "Cholesterol Level (mg/dl)", min_value=50, max_value=600, value=200
)
max_hr = st.number_input(
    "Max Heart Rate (Dil ki max speed)", min_value=60, max_value=220, value=150
)
oldpeak = st.number_input(
    "Oldpeak (ST depression level)", min_value=-3.0, max_value=10.0, value=1.0
)

# 2. User-Friendly Dropdowns
sex = st.selectbox("Gender (Linga)", ["Male", "Female"])
fasting_bs_choice = st.selectbox(
    "Fasting Blood Sugar > 120 mg/dl?", ["No", "Yes"]
)

chest_pain = st.selectbox(
    "Chest Pain Type (Chati me dard ka prakar)",
    [
        "Typical Angina (Chati me teez dabav)",
        "Atypical Angina (Akaasmat dard)",
        "Non-Anginal Pain (Samanya dard)",
        "Asymptomatic (Koil lakshan nahi)",
    ],
)

ecg = st.selectbox(
    "Resting ECG Result",
    ["Normal", "ST-T Wave Abnormality", "Left Ventricular Hypertrophy"],
)

exercise_angina_choice = st.selectbox(
    "Exercise karne par chati me dard hota hai?", ["No", "Yes"]
)

st_slope_choice = st.selectbox(
    "ST Slope (Heart Graph Slope)", ["Upward (Up)", "Flat", "Downward (Down)"]
)

# 3. User Inputs ko Model ke ENCODED format me convert karna
sex_m = 1 if sex == "Male" else 0
fasting_bs = 1 if fasting_bs_choice == "Yes" else 0

cp_ata = 1 if chest_pain == "Atypical Angina (Akaasmat dard)" else 0
cp_nap = 1 if chest_pain == "Non-Anginal Pain (Samanya dard)" else 0
cp_ta = 1 if chest_pain == "Typical Angina (Chati me teez dabav)" else 0

ecg_normal = 1 if ecg == "Normal" else 0
ecg_st = 1 if ecg == "ST-T Wave Abnormality" else 0

ex_angina = 1 if exercise_angina_choice == "Yes" else 0

st_flat = 1 if st_slope_choice == "Flat" else 0
st_up = 1 if st_slope_choice == "Upward (Up)" else 0

# Predict Button
if st.button("Predict Result (Check Karein)"):
  input_features = np.array([[
      age,
      resting_bp,
      cholesterol,
      fasting_bs,
      max_hr,
      oldpeak,
      sex_m,
      cp_ata,
      cp_nap,
      cp_ta,
      ecg_normal,
      ecg_st,
      ex_angina,
      st_flat,
      st_up,
  ]])

  prediction = model.predict(input_features)

  if prediction[0] == 1:
    st.error(
        "⚠️ Result: Heart Disease Risk Detected! Doctor se consult karein."
    )
  else:
    st.success("✅ Result: Normal (No Heart Disease Risk Found)")
