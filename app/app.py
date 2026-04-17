import streamlit as st
import pandas as pd
import joblib

model = joblib.load("../models/model.pkl")

st.title("Employee Performance Predictor")

age = st.slider("Age", 20, 60)
experience = st.slider("Experience", 1, 20)
training = st.slider("Training Hours", 0, 100)
attendance = st.slider("Attendance", 0.5, 1.0)
feedback = st.slider("Feedback Score", 1.0, 5.0)

if st.button("Predict"):
    data = pd.DataFrame([[age, experience, training, attendance, feedback]],
                        columns=["age","experience","training_hours","attendance","feedback_score"])

    pred = model.predict(data)

    st.success(f"Prediction: {pred[0]}")