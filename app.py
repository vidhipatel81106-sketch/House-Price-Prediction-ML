

import streamlit as st
import pandas as pd
import joblib

# Page configuration
st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏡",
    layout="wide"
)

# Load trained model
model = joblib.load("house_price_model.pkl")

# Initialize prediction history
if "prediction_history" not in st.session_state:
    st.session_state.prediction_history = []




# Custom CSS
st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #081426, #102442, #172554);
    color: #F1F5F9;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #071326, #142A47);
    border-right: 1px solid #29466B;
}

/* Main title */
.main-title {
    font-size: 44px;
    font-weight: 800;
    color: #FFFFFF;
    text-align: center;
    margin-bottom: 8px;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #93C5FD;
    font-size: 18px;
    margin-bottom: 35px;
}

/* Section headings */
.section-title {
    color: #60A5FA;
    font-size: 24px;
    font-weight: 700;
}

/* Input cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(20, 42, 71, 0.9);
    border: 1px solid #29466B;
    border-radius: 18px;
    padding: 12px;
}

/* Text */
.stApp label,
.stApp p,
.stApp h1,
.stApp h2,
.stApp h3 {
    color: #F1F5F9;
}

/* Input fields */
.stNumberInput input {
    background-color: #102442;
    color: #FFFFFF;
    border: 1px solid #3B82F6;
    border-radius: 10px;
}

/* Select boxes */
.stSelectbox div[data-baseweb="select"] {
    background-color: #102442;
    color: #FFFFFF;
    border-radius: 10px;
}

/* Buttons */
div.stButton > button {
    background: linear-gradient(90deg, #2563EB, #4F46E5);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 13px;
    font-size: 18px;
    font-weight: bold;
    width: 100%;
    transition: 0.3s ease;
}

div.stButton > button:hover {
    background: linear-gradient(90deg, #1D4ED8, #4338CA);
    color: white;
    border: 1px solid #93C5FD;
    transform: translateY(-2px);
    box-shadow: 0 5px 18px rgba(37, 99, 235, 0.35);
}

/* Metric cards */
[data-testid="stMetric"] {
    background: #142A47;
    border: 1px solid #29466B;
    padding: 22px;
    border-radius: 16px;
}

/* Dividers */
hr {
    border-color: #29466B;
}

/* Footer */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# Sidebar
with st.sidebar:
    st.title("🏡 HousePredict")
    st.markdown("---")

    st.subheader("About the Project")
    st.write(
        "An intelligent house price prediction system "
        "powered by Machine Learning."
    )

    st.markdown("---")
    st.subheader("Technology Used")
    st.write("🐍 Python")
    st.write("📊 Pandas & NumPy")
    st.write("🤖 Scikit-learn")
    st.write("🎨 Streamlit")
    st.write("🌳 Decision Tree Regressor")

    st.markdown("---")
    st.caption("Machine Learning Project")

# Main heading
st.markdown(
    '<div class="main-title">🏠 House Price Prediction System</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Smart predictions powered by Machine Learning</div>',
    unsafe_allow_html=True
)

st.divider()

# Input section
st.markdown(
    '<div class="section-title">🏡 Enter House Details</div>',
    unsafe_allow_html=True
)

st.write(
    "Provide the property information below to estimate its price."
)

col1, col2 = st.columns(2)

# Property details
with col1:
    with st.container(border=True):
        st.subheader("🏠 Property Details")

        bedrooms = st.number_input(
            "Bedrooms", 0, 20, 3
        )

        bathrooms = st.number_input(
            "Bathrooms", 0.0, 15.0, 2.0, step=0.5
        )

        floors = st.number_input(
            "Floors", 1.0, 5.0, 1.0, step=0.5
        )

        waterfront = st.selectbox(
            "Waterfront",
            [0, 1],
            format_func=lambda x: "Yes" if x == 1 else "No"
        )

        view = st.number_input(
            "View (0-4)", 0, 4, 0
        )

        condition = st.number_input(
            "Condition (1-5)", 1, 5, 3
        )

        grade = st.number_input(
            "Grade (1-13)", 1, 13, 7
        )

# Area and location
with col2:
    with st.container(border=True):
        st.subheader("📐 Area & Location")

        sqft_living = st.number_input(
            "Living Area (sqft)", 0.0, value=1800.0
        )

        sqft_lot = st.number_input(
            "Lot Area (sqft)", 0.0, value=5000.0
        )

        sqft_above = st.number_input(
            "Above Ground Area (sqft)", 0.0, value=1800.0
        )

        sqft_basement = st.number_input(
            "Basement Area (sqft)", 0.0, value=0.0
        )

        sqft_living15 = st.number_input(
            "Nearby Average Living Area (sqft)",
            0.0, value=1800.0
        )

        yr_built = st.number_input(
            "Year Built", 1800, 2026, 2000
        )

        yr_renovated = st.number_input(
            "Year Renovated (0 if never)", 0, 2026, 0
        )

        lat = st.number_input(
            "Latitude", value=47.5, format="%.6f"
        )

        long = st.number_input(
            "Longitude", value=-122.2, format="%.6f"
        )

st.divider()

# Prediction section
st.markdown(
    '<div class="section-title">✨ Generate Prediction</div>',
    unsafe_allow_html=True
)

if st.button("🔍 Predict House Price", use_container_width=True):

    # Prepare input data
    input_data = pd.DataFrame([{
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "sqft_living": sqft_living,
        "sqft_lot": sqft_lot,
        "floors": floors,
        "waterfront": waterfront,
        "view": view,
        "condition": condition,
        "grade": grade,
        "sqft_above": sqft_above,
        "sqft_basement": sqft_basement,
        "yr_built": yr_built,
        "yr_renovated": yr_renovated,
        "lat": lat,
        "long": long,
        "sqft_living15": sqft_living15
    }])

    # Predict house price
    prediction = model.predict(input_data)[0]

    # Save prediction in history
    st.session_state.prediction_history.append({
        "Bedrooms": bedrooms,
        "Bathrooms": bathrooms,
        "Living Area": sqft_living,
        "Predicted Price": round(float(prediction), 2)
    })

    # Display result
    st.markdown("### 🎉 Prediction Result")
    st.success("Your house price prediction is ready!")

    st.metric(
        label="Estimated House Price",
        value=f"{prediction:,.2f}"
    )

    st.info(
        "This estimate is generated by the trained "
        "Decision Tree model. The value is expressed "
        "in the same units as the training dataset."
    )

# Model Performance
st.divider()

st.markdown("## 📈 Model Performance")

st.write(
    "The following metrics show how well our "
    "Decision Tree model predicts house prices."
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "R² Score",
        "66.59%"
    )

with col2:
    st.metric(
        "MAE",
        "10.1620"
    )

with col3:
    st.metric(
        "RMSE",
        "17.3299"
    )

st.caption(
    "Performance metrics are based on the test dataset."
)

# Prediction history
st.divider()

st.markdown("## 📊 Prediction History")

if st.session_state.prediction_history:

    history_df = pd.DataFrame(
        st.session_state.prediction_history
    )

    st.dataframe(
        history_df,
        use_container_width=True
    )

    if st.button("🗑️ Clear Prediction History"):
        st.session_state.prediction_history = []
        st.rerun()

else:
    st.info(
        "No predictions made yet. Try predicting a house price!"
    )

# Footer
st.divider()

st.markdown(
    "<center>🏡 House Price Prediction System | "
    "Powered by Machine Learning</center>",
    unsafe_allow_html=True
)
