import streamlit as st
import numpy as np
import pandas as pd
import pickle

# Load the saved model, scaler, and features
with open('model.pkl', 'rb') as file:
    model = pickle.load(file)

with open('scaler.pkl', 'rb') as f:
    scaler = pickle.load(f)

with open('features_list.pkl', 'rb') as f:
    feature_order = pickle.load(f)

# Page Configuration
st.set_page_config(page_title="Bike Rental Predictor", layout="centered")

# Title Section
st.title("🚲 Bike Rental Prediction App")
st.markdown("### Provide input details below to estimate bike rentals")

# --- Input Section Layout ---
with st.expander("🧮 Numerical Features", expanded=True):
    col1, col2 = st.columns(2)

    with col1:
        hour = st.slider("Hour of the Day (0-23)", 0, 23, value= 12)
        temp = st.number_input("Temperature (°C)", value=20.0)
        humidity = st.number_input("Humidity (%)", value=50.0)
        wind = st.number_input("Wind Speed (m/s)", value=2.0)

    with col2:
        visibility = st.number_input("Visibility (10m)", value=2000)
        dew_temp = st.number_input("Dew Point Temperature (°C)", value=10.0)
        sunlight = st.number_input("Solar Radiation (MJ/m²)", value=0.5)
        rain = st.number_input("Rainfall (mm)", value=0.0)
        snow = st.number_input("Snowfall (cm)", value=0.0)

with st.expander("📊 Categorical Features", expanded=True):
    col1, col2 = st.columns(2)

    with col1:
        season = st.selectbox("Season", ['Spring', 'Summer', 'Autumn', 'Winter'])
        holiday = st.radio("Holiday", ['No Holiday', 'Holiday'])

    with col2:
        functioning_day = st.radio("Functioning Day", ['Yes', 'No'])
        weekend = st.radio("Weekend", ['Yes', 'No'])
        timeshift = st.radio("Daylight Saving Time (Timeshift)", ['Yes', 'No'])
    
# --- Feature Encoding ---
season_spring = 1 if season == 'Spring' else 0
season_summer = 1 if season == 'Summer' else 0
season_autumn = 1 if season == 'Autumn' else 0
season_winter = 1 if season == 'Winter' else 0
holiday_val = 1 if holiday == 'Holiday' else 0
functioning_day_val = 1 if functioning_day == 'Yes' else 0
weekend_val = 1 if weekend == 'Yes' else 0
timeshift_val = 1 if timeshift == 'Yes' else 0

# Input Dictionary
input_dict = {
    'hour': hour,
    'temp': temp,
    'humidity': humidity,
    'wind': wind,
    'visibility': visibility,
    'dew_temp': dew_temp,
    'sunlight': sunlight,
    'rain': rain,
    'snow': snow,
    'Spring': season_spring,
    'Summer': season_summer,
    'Autumn': season_autumn,
    'Winter': season_winter,
    'holiday': holiday_val,
    'functioning_day': functioning_day_val,
    'weekend': weekend_val,
    'timeshift': timeshift_val
}

# DataFrame creation and prediction
input_df = pd.DataFrame([input_dict])[feature_order]
input_scaled = scaler.transform(input_df)

# --- Prediction Output ---
if st.button("🔍 Predict"):
    prediction = model.predict(input_scaled)
    st.success(f"✅ Estimated number of bikes rented: **{int(prediction[0]) * 10}**")

    
