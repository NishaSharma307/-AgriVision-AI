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

# Multiple Crop Analysis
st.header("🌾 Multiple Crop Analysis")

crop = st.selectbox(
    "Select Your Crop",
    ["Wheat", "Rice", "Maize", "Cotton"]
)

area = st.number_input(
    "Enter Land Area (Acres)",
    min_value=0.1,
    value=2.0
)

# Environmental Parameters
st.header("🌱 Crop Health Analysis")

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

# Crop Health and Yield Prediction
if st.button("Analyze Crop"):

    if ndvi >= 0.70:
        status = "Healthy 🌱"
        factor = 1.0

    elif ndvi >= 0.40:
        status = "Moderate 🌾"
        factor = 0.8

    else:
        status = "Needs Attention ⚠️"
        factor = 0.6

    yield_rates = {
        "Wheat": 18,
        "Rice": 22,
        "Maize": 20,
        "Cotton": 8
    }

    estimated_yield = (
        area * yield_rates[crop] * factor
    )

    st.header("📊 Prediction Results")
    st.success(status)

    st.write("Selected Crop:", crop)
    st.write("Land Area:", area, "Acres")
    st.write("NDVI:", ndvi)
    st.write("Rainfall:", rainfall, "mm")
    st.write("Temperature:", temperature, "°C")

    st.subheader("🌾 Estimated Crop Yield")

    st.metric(
        "Estimated Production",
        f"{estimated_yield:.2f} Quintals"
    )

    st.info("Yield is a demonstration estimate.")

# Weather Based Crop Recommendation
st.markdown("---")

st.header("🌦️ Weather-Based Crop Recommendation")

st.write(
    "Get crop suggestions based on rainfall "
    "and temperature."
)

if st.button("Recommend Suitable Crop"):

    if rainfall >= 100 and temperature >= 25:
        recommendation = "Rice 🌾"

    elif rainfall >= 50 and temperature < 30:
        recommendation = "Wheat 🌱"

    elif rainfall >= 40 and temperature >= 25:
        recommendation = "Maize 🌽"

    elif temperature >= 30:
        recommendation = "Cotton 🌿"

    else:
        recommendation = "More weather information needed."

    st.success(
        f"Suggested Crop: {recommendation}"
    )

    st.info(
        "This is a rule-based demonstration. "
        "Actual crop suitability also depends on soil, "
        "season, irrigation and local conditions."
    )

# Farm Data Visualization
st.markdown("---")

st.header("📈 Farm Data Visualization")

farm_data = pd.DataFrame({
    "Farm": ["Farm 1", "Farm 2", "Farm 3", "Farm 4", "Farm 5"],
    "NDVI": [0.82, 0.45, 0.30, 0.75, 0.60],
    "Rainfall": [65, 35, 20, 60, 50]
})

st.subheader("🌱 Crop Health Graph")

st.bar_chart(
    farm_data.set_index("Farm")["NDVI"]
)

st.subheader("🌧️ Rainfall Comparison")

st.bar_chart(
    farm_data.set_index("Farm")["Rainfall"]
)

st.caption("Graphs use sample demonstration data.")

st.markdown("---")

st.caption(
    "AgriVision AI | Smart Agriculture Project"
)
# Soil Analysis System
st.markdown("---")
st.header("🧪 Soil Analysis System")

soil_ph = st.number_input("Soil pH", min_value=0.0, max_value=14.0, value=6.5)
nitrogen = st.number_input("Nitrogen (N)", min_value=0, value=50)
phosphorus = st.number_input("Phosphorus (P)", min_value=0, value=40)
potassium = st.number_input("Potassium (K)", min_value=0, value=40)

if st.button("Analyze Soil"):
    st.subheader("Soil Analysis Result")

    if soil_ph < 5.5:
        st.warning("Soil is acidic.")
    elif soil_ph > 7.5:
        st.warning("Soil is alkaline.")
    else:
        st.success("Soil pH is in a suitable range.")

    st.write("Nitrogen:", nitrogen)
    st.write("Phosphorus:", phosphorus)
    st.write("Potassium:", potassium)

    if nitrogen < 30:
        st.info("Nitrogen level is low.")
    if phosphorus < 20:
        st.info("Phosphorus level is low.")
    if potassium < 20:
        st.info("Potassium level is low.")
    st.subheader("🌿 Fertilizer Recommendation")

    if nitrogen < 30:
        st.info("Nitrogen is low. Consider a nitrogen-rich fertilizer.")

    if phosphorus < 20:
        st.info("Phosphorus is low. Consider a phosphorus-rich fertilizer.")

    if potassium < 20:
        st.info("Potassium is low. Consider a potassium-rich fertilizer.")

    if nitrogen >= 30 and phosphorus >= 20 and potassium >= 20:
        st.success("NPK levels are within the demo's normal range.")

    if soil_ph < 5.5 or soil_ph > 7.5:
        st.warning("Check soil pH before selecting any fertilizer.")
    st.caption("Demo analysis based on simple rules, not a laboratory soil test.")
# Crop Leaf Image Upload
st.markdown("---")
st.header("🍃 Crop Disease Detection")

uploaded_leaf = st.file_uploader(
    "Upload Crop Leaf Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_leaf is not None:
    st.image(uploaded_leaf, caption="Uploaded Crop Leaf", use_container_width=True)
    st.success("Leaf image uploaded successfully!")
    st.info("Image upload is working. Disease identification requires a trained ML model.")
