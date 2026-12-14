import streamlit as st
import joblib
import pandas as pd

model = joblib.load("AutoFuel_Ridge_Model.pkl")

st.title("AutoFuel - Car Fuel Efficiency Predictor")

st.write("Predict your car's fuel efficiency using Machine Learning.")

st.header("Enter Car Specifications")

cylinders = st.number_input("Cylinders", min_value=3, max_value=12, value=4)

displacement = st.number_input(
    "Displacement", min_value=50.0, max_value=500.0, value=150.0
)

horsepower = st.number_input("Horsepower", min_value=30.0, max_value=300.0, value=100.0)

weight = st.number_input("Weight (kg)", min_value=500.0, max_value=3000.0, value=1200.0)

acceleration = st.number_input(
    "Acceleration", min_value=5.0, max_value=30.0, value=15.0
)

model_year = st.number_input("Model Year", min_value=70, max_value=82, value=76)

if st.button("Predict Fuel Efficiency"):

    input_data = pd.DataFrame(
        [
            {
                "cylinders": cylinders,
                "displacement": displacement,
                "horsepower": horsepower,
                "weight": weight,
                "acceleration": acceleration,
                "model year": model_year,
            }
        ]
    )

    prediction = model.predict(input_data)

    st.success(f"Predicted Fuel Efficiency: {prediction[0]:.2f} km/L")
