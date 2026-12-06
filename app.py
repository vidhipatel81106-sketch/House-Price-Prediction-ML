import streamlit as st
import pandas as pd
import joblib

# Page configuration
st.set_page_config(
    page_title="HousePredict | Price Estimator",
    page_icon="🏡",
    layout="wide"
)

# Load model
model = joblib.load("house_price_model.pkl")

# Session state
if "prediction_history" not in st.session_state:
    st.session_state.prediction_history = []

if "latest_prediction" not in st.session_state:
    st.session_state.latest_prediction = None


# ================= CUSTOM CSS =================

st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #f8f5e9, #f2eddb, #e8ead9);
    color: #243b2b;
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #183d2b, #28533b);
    border-right: 2px solid #c9a96e;
}

[data-testid="stSidebar"] * {
    color: #fff8e8;
}

/* Main heading */
.main-title {
    color: #183d2b;
    font-size: 40px;
    font-weight: 800;
    text-align: center;
    margin-bottom: 5px;
}

.subtitle {
    color: #697c58;
    text-align: center;
    font-size: 17px;
    font-style: italic;
    margin-bottom: 25px;
}

/* Section titles */
.section-title {
    color: #234832;
    font-size: 25px;
    font-weight: 750;
}

/* Input cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255, 255, 255, 0.75);
    border: 1px solid #e1d2ad;
    border-radius: 18px;
    padding: 15px;
    box-shadow: 0 5px 18px rgba(55, 70, 42, 0.08);
}

/* General text */
.stApp p,
.stApp label,
.stApp h1,
.stApp h2,
.stApp h3 {
    color: #263e2e;
}

/* Input fields */
.stNumberInput input {
    background-color: #fffdf7;
    color: #263e2e;
    border: 1px solid #d7c59e;
    border-radius: 9px;
}

/* Select box */
.stSelectbox div[data-baseweb="select"] > div {
    background-color: #fffdf7;
    border-color: #d7c59e;
    color: #263e2e;
}

/* Buttons */
div.stButton > button {
    background: linear-gradient(90deg, #234832, #47734b);
    color: #fff8e8;
    border: 2px solid #c9a96e;
    border-radius: 12px;
    padding: 12px;
    font-size: 17px;
    font-weight: 700;
    transition: 0.3s ease;
}

div.stButton > button:hover {
    background: linear-gradient(90deg, #183d2b, #315c3c);
    color: #ffffff;
    transform: translateY(-2px);
    box-shadow: 0 5px 15px rgba(35, 72, 50, 0.2);
}

/* Metric cards */
[data-testid="stMetric"] {
    background: #fffdf7;
    border: 1px solid #e1d2ad;
    padding: 18px;
    border-radius: 15px;
    box-shadow: 0 4px 14px rgba(55, 70, 42, 0.08);
}

[data-testid="stMetricLabel"] {
    color: #61764e;
}

[data-testid="stMetricValue"] {
    color: #234832;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border: 1px solid #d7c59e;
    border-radius: 12px;
}

/* Divider */
hr {
    border-color: #d7c59e;
}

/* Footer */
footer {
    visibility: hidden;
}

/* FIX: Sidebar text visibility */
[data-testid="stSidebar"] *,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] li {
    color: #fff8e8 !important;
}

/* Sidebar captions and technology list */
[data-testid="stSidebar"] .stCaption,
[data-testid="stSidebar"] .stMarkdown {
    color: #fff8e8 !important;
}

/* FIX: Information and message boxes */
[data-testid="stAlert"] {
    background: #fff8e8 !important;
    border: 1px solid #c9a96e !important;
    border-radius: 12px;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span,
[data-testid="stAlert"] div {
    color: #234832 !important;
}

</style>
""", unsafe_allow_html=True)


# ================= SIDEBAR =================

with st.sidebar:
    st.markdown("# 🏡 HousePredict")
    st.caption("PREDICT • PLAN • BUY SMART")

    st.markdown("---")

    st.subheader("About the Project")
    st.write(
        "An intelligent house price prediction system "
        "powered by Machine Learning."
    )

    st.markdown("---")

    st.subheader("Technology Used")
    st.write("☑ Python")
    st.write("☑ Pandas & NumPy")
    st.write("☑ Scikit-learn")
    st.write("☑ Streamlit")
    st.write("☑ Decision Tree Regressor")

    st.markdown("---")
    st.caption("Machine Learning Project ❤️")


# ================= MAIN HEADER =================

st.markdown(
    '<div class="main-title">🏡 House Price Prediction System</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Smart predictions powered by Machine Learning'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ================= INPUT SECTION =================

st.markdown(
    '<div class="section-title">🏠 Enter House Details</div>',
    unsafe_allow_html=True
)

st.write("Provide the property information below to estimate its price.")

col1, col2 = st.columns(2)

# Property details
with col1:
    with st.container(border=True):
        st.subheader("🏠 Property Details")

        bedrooms = st.number_input("Bedrooms", 0, 20, 3)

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

        view = st.number_input("View (0-4)", 0, 4, 0)

        condition = st.number_input("Condition (1-5)", 1, 5, 3)

        grade = st.number_input("Grade (1-13)", 1, 13, 7)


# Area and location
with col2:
    with st.container(border=True):
        st.subheader("📍 Area & Location")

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


# ================= PREDICTION =================

st.divider()

st.markdown(
    '<div class="section-title">✨ Generate Prediction</div>',
    unsafe_allow_html=True
)

if st.button("🏡  Predict House Price", use_container_width=True):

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

    prediction = model.predict(input_data)[0]

    st.session_state.latest_prediction = float(prediction)

    st.session_state.prediction_history.append({
        "Bedrooms": bedrooms,
        "Bathrooms": bathrooms,
        "Living Area": sqft_living,
        "Predicted Price": round(float(prediction), 2)
    })


# ================= RESULT SECTION =================

if st.session_state.latest_prediction is not None:

    st.divider()

    result_col, info_col = st.columns([1.5, 1])

    with result_col:
        with st.container(border=True):
            st.subheader("✨ Prediction Result")
            st.success("Your house price prediction is ready!")

            st.metric(
                "Estimated House Price",
                f"{st.session_state.latest_prediction:,.2f}"
            )

            st.caption(
                "Prediction generated using the trained "
                "Decision Tree model."
            )

    with info_col:
        with st.container(border=True):
            st.subheader("📌 Important Note")
            st.write(
                "This estimate is based on the property details "
                "you entered. The value is expressed in the "
                "same units as the training dataset."
            )


# ================= MODEL PERFORMANCE =================

st.divider()

st.markdown("## 📈 Model Performance")

st.write("Performance of our trained Decision Tree model.")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("R² Score", "66.59%")

with col2:
    st.metric("MAE", "10.1620")

with col3:
    st.metric("RMSE", "17.3299")

st.caption("Metrics are based on the test dataset.")


# ================= PREDICTION HISTORY =================

st.divider()

st.markdown("## 📊 Prediction History")

if st.session_state.prediction_history:

    history_df = pd.DataFrame(
        st.session_state.prediction_history
    )

    st.dataframe(
        history_df,
        use_container_width=True,
        hide_index=True
    )

    if st.button("🗑️ Clear Prediction History"):
        st.session_state.prediction_history = []
        st.session_state.latest_prediction = None
        st.rerun()

else:
    st.info(
        "No predictions made yet. Try predicting a house price!"
    )


# ================= FOOTER =================

st.divider()

st.markdown(
    "<center>🏡 House Price Prediction System | "
    "Powered by Machine Learning ❤️</center>",
    unsafe_allow_html=True
)
