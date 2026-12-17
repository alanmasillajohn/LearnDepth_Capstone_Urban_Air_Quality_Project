import streamlit as st
import pandas as pd
import joblib
import numpy as np

st.set_page_config(page_title = "Air Quality Category Prediction", page_icon = "🌍")

st.title("Urban Air Quality Category Prediction")
st.write("Enter environmental and pollutant observations to predict an air-quality category.")

MODEL_FILE = "air_quality_decision_tree_pipeline.pkl"

feature_columns = ["Temperature", "Humidity", "PM2.5", "PM10", "NO2", "SO2", "CO", "Proximity_to_Industrial_Areas", "Population_Density", "PM_Total", "Pollution_Gas_Total"]

try:
    model = joblib.load(MODEL_FILE)

except FileNotFoundError:
    st.error("Model file not found. Run the notebook first to train and save the model.")
    st.stop()

temperature = st.number_input("Temperature (°C)", value = 30.0)
humidity = st.number_input("Humidity (%)", min_value = 0.0, max_value = 100.0, value = 65.0)
pm25 = st.number_input("PM2.5", min_value = 0.0, value = 15.0)
pm10 = st.number_input("PM10", min_value = 0.0, value = 25.0)
no2 = st.number_input("NO2", min_value = 0.0, value = 25.0)
so2 = st.number_input("SO2", min_value = 0.0, value = 8.0)
co = st.number_input("CO", min_value = 0.0, value = 1.1)
industrial = st.number_input("Proximity to Industrial Areas (km)", min_value = 0.0, value = 9.0)
population = st.number_input("Population Density (people/km²)", min_value = 0.0, value = 500.0)

if st.button("Predict Air Quality"):
    if not (0 <= humidity <= 100):
        st.error("Humidity must be between 0 and 100.")
        st.stop()

    pm_total = pm25 + pm10
    gas_total = no2 + so2 + co

    new_data = pd.DataFrame({"Temperature": [temperature], "Humidity": [humidity], "PM2.5": [pm25], "PM10": [pm10],
                             "NO2": [no2], "SO2": [so2], "CO": [co], "Proximity_to_Industrial_Areas": [industrial],
                             "Population_Density": [population], "PM_Total": [pm_total], "Pollution_Gas_Total": [gas_total]})

    prediction = model.predict(new_data[feature_columns])[0]
    probabilities = model.predict_proba(new_data[feature_columns])[0]

    st.subheader("Prediction")
    st.success(f"Air Quality Category: {prediction}")

    probability_table = pd.DataFrame({"Category": model.classes_, "Probability": probabilities}).sort_values("Probability", ascending=False)

    st.subheader("Class probabilities")
    st.dataframe(probability_table, use_container_width = True)
