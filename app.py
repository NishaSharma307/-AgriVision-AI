import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="AgriVision AI",
    page_icon="🌱",
    layout="wide"
)

st.title("🌱 AgriVision AI")
st.subheader("Smart Crop Health & Yield Prediction System")

st.success("Welcome to Intelligent Farming Dashboard")

st.header("🌾 Crop Health Analysis")

ndvi = st.number_input(
    "Enter NDVI Value",
    min_value=0.0,
    max_value=1.0,
    value=0.65
)

rainfall = st.number_input(
    "Rainfall (mm)",
    min_value=0,
    value=55
)

temperature = st.number_input(
    "Temperature (°C)",
    min_value=0,
    max_value=60,
    value=30
)

if st.button("Predict Crop Health"):

    if ndvi >= 0.70:
        status = "Healthy 🌱"
    elif ndvi >= 0.40:
        status = "Moderate 🌾"
    else:
        status = "Needs Attention ⚠️"

    st.subheader("Prediction Result")
    st.success(status)

    st.write("NDVI:", ndvi)
    st.write("Rainfall:", rainfall, "mm")
    st.write("Temperature:", temperature, "°C")

st.markdown("---")

st.header("📊 Farm Data Visualization")

farm_data = pd.DataFrame({
    "Farm": ["Farm 1", "Farm 2", "Farm 3", "Farm 4", "Farm 5"],
    "NDVI": [0.82, 0.45, 0.30, 0.75, 0.60],
    "Rainfall": [65, 35, 20, 60, 50]
})

st.subheader("🌱 Crop Health (NDVI) Graph")
st.bar_chart(farm_data.set_index("Farm")["NDVI"])

st.subheader("🌧️ Rainfall Comparison")
st.bar_chart(farm_data.set_index("Farm")["Rainfall"])

st.caption("Note: Graphs use sample demonstration data.")

st.markdown("---")
st.caption("AgriVision AI | Smart Agriculture Project")

