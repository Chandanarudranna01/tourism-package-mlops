
import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("best_model.pkl")

st.title("Tourism Package Prediction")

st.write("Enter customer details")

age = st.number_input("Age", value=30)
city_tier = st.number_input("City Tier", value=1)
duration_pitch = st.number_input("Duration Of Pitch", value=20)
monthly_income = st.number_input("Monthly Income", value=30000)

if st.button("Predict"):

    input_data = pd.DataFrame({
        "Age":[age],
        "CityTier":[city_tier],
        "DurationOfPitch":[duration_pitch],
        "MonthlyIncome":[monthly_income]
    })

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("Customer is likely to purchase the package.")
    else:
        st.error("Customer is unlikely to purchase the package.")
