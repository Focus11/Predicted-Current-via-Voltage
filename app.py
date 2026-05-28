import streamlit as st
import pandas as pd
import joblib

# Load saved model
model = joblib.load("current_prediction_model.pkl")

# App title
st.title("Current Prediction App")

# Description
st.write("Enter voltage to predict current")

# User input
voltage = st.number_input("Enter Voltage:", min_value=0.0, value=5.0)

# Predict button
if st.button("Predict Current"):

    input_data = pd.DataFrame({
        "voltage": [voltage]
    })

    prediction = model.predict(input_data)

    st.success(f"Predicted Current: {prediction[0]:.2f} A")