import streamlit as st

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

st.caption("AgriVision AI | Smart Agriculture Project")
