
import streamlit as st
import pandas as pd
import joblib
import os

# Get project folder path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model.joblib")

# Feature order
FEATURES = ["pclass", "sex", "age", "fare"]

# Load trained model
@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


# Page configuration
st.set_page_config(
    page_title="Titanic Survival Predictor",
    page_icon="🚢"
)

# App title
st.title("🚢 Titanic Survival Prediction")

st.write(
    "Predict the estimated survival chance of a Titanic passenger."
)

st.subheader("Enter Passenger Details")

# User inputs
pclass = st.selectbox(
    "Passenger Class",
    [1, 2, 3]
)

sex = st.radio(
    "Gender",
    ["Female", "Male"]
)

age = st.slider(
    "Age",
    1, 80, 30
)

fare = st.slider(
    "Ticket Fare",
    0, 500, 30
)

# Prediction
if st.button("Predict Survival"):

    try:
        model = load_model()

        sex_value = 1 if sex == "Female" else 0

        input_data = pd.DataFrame(
            [[pclass, sex_value, age, fare]],
            columns=FEATURES
        )

        probability = model.predict_proba(input_data)[0][1]

        st.subheader("Prediction Result")

        st.metric(
            "Estimated Survival Probability",
            f"{probability:.2%}"
        )

        if probability >= 0.5:
            st.success("The model predicts: Likely to Survive")
        else:
            st.warning("The model predicts: Unlikely to Survive")

        st.caption(
            "Educational example based on the historical Titanic dataset. "
            "This is not a real-world prediction or advice."
        )

    except FileNotFoundError:
        st.error("Model file is missing. Please add model.joblib.")

    except Exception as e:
        st.exception(e)
