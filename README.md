
# Titanic Survival Prediction App 🚢

## Project Overview
This project is an interactive Machine Learning web application built using Streamlit. It predicts the estimated survival probability of a Titanic passenger based on the passenger's details.

## Technologies Used
- Python
- Streamlit
- Pandas
- Scikit-learn
- Joblib

## Machine Learning Model
- Algorithm: Decision Tree Classifier
- Dataset: Titanic Dataset
- Target: Passenger Survival Prediction

## Features
- Select passenger class (1, 2, or 3)
- Choose passenger gender
- Adjust passenger age using a slider
- Adjust ticket fare using a slider
- Get real-time survival probability
- Display prediction results

## Project Files
- `app.py` – Streamlit application
- `model.joblib` – Trained Machine Learning model
- `requirements.txt` – Required Python libraries

## How to Run Locally

1. Install the required packages:

   `pip install -r requirements.txt`

2. Run the application:

   `streamlit run app.py`

## Output
The application displays the estimated survival probability and predicts whether the passenger is likely to survive or unlikely to survive.

## Disclaimer
This project is developed for educational purposes using the historical Titanic dataset. Predictions are not real-world advice.
