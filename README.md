# 🫀 Heart Disease Prediction System

An end-to-end Machine Learning web application designed to predict the risk of heart disease based on patient health indicators. Built with **Python**, **Scikit-Learn**, and **Streamlit**, and deployed on Streamlit Cloud.

🔗 **[Click Here for Live Demo](https://heart-stroke-prediction-by-johri.streamlit.app/)**

---

## 📌 Overview

Heart disease is one of the leading causes of health complications worldwide. Early detection can significantly improve health outcomes. This project builds a machine learning pipeline using clinical health data to assess heart disease risk instantly through an interactive, user-friendly UI.

---

## ✨ Features

- **Interactive UI:** Simple dropdowns and numeric inputs for clinical parameter entry.
- **Real-Time Prediction:** Instant classification of Heart Disease Risk vs. Normal condition.
- **Categorical Feature Encoding:** Automatically maps user inputs to model-compatible One-Hot encoded representations.
- **Cached Model Loading:** Uses `@st.cache_resource` for quick model loading and reduced runtime delay.

---

## 🛠️ Tech Stack & Tools

| Category | Tools / Libraries |
| :--- | :--- |
| **Language** | Python 3.x |
| **Machine Learning** | Scikit-Learn |
| **Data Processing** | Pandas, NumPy |
| **Visualization** | Seaborn, Matplotlib |
| **Web Framework** | Streamlit |
| **Deployment** | Streamlit Cloud |

---

## 📊 Dataset & Features Used

The model uses clinical parameters to make predictions:

1. **Age** & **Gender**
2. **Resting Blood Pressure (RestingBP)**
3. **Cholesterol Level**
4. **Fasting Blood Sugar (FastingBS > 120 mg/dl)**
5. **Chest Pain Type** *(Typical, Atypical, Non-Anginal, Asymptomatic)*
6. **Resting ECG Results** *(Normal, ST-T Wave Abnormality, Left Ventricular Hypertrophy)*
7. **Max Heart Rate (MaxHR)** & **Exercise-Induced Angina**
8. **Oldpeak (ST Depression)** & **ST Slope** *(Upward, Flat, Downward)*

---

## 🚀 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/vanshjohri09-collab/heart-disease-app.git](https://github.com/vanshjohri09-collab/heart-disease-app.git)
   cd heart-disease-app
