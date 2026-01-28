import streamlit as st
import joblib
from feature_extraction import extract_features
import pandas as pd

# Load model
model = joblib.load("model.pkl")

st.title("🔐 Phishing URL Detector")

url = st.text_input("Enter URL")

if st.button("Check URL"):
    features = extract_features(url)
    df = pd.DataFrame([features])
    prediction = model.predict(df)[0]
    prob = model.predict_proba(df)[0][1]

    if prediction == 1:
        st.error(f"⚠️ Phishing URL Detected!\nRisk Score: {prob:.2f}")
    else:
        st.success(f"✅ Legitimate URL\nRisk Score: {prob:.2f}")
