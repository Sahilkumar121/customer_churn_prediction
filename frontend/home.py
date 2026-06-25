import streamlit as stl
import requests

PREDICT_API = "http://localhost:8000/predict"


stl.title("Customer Churn Prediction")

stl.markdown("Enter all the field Provide below:")


gender = stl.selectbox(label="Gender", options=["Male", "Female"])

seniorCitizen = stl.selectbox(label="Senior Citizen", options=[1, 0])

partner = stl.selectbox(label="Partner", options=["Yes", "No"])

dependents = stl.selectbox(label="Dependent", options=["Yes", "No"])

tenure = stl.number_input(label="tenure", step=1, min_value=0)

phoneService = stl.selectbox(label="Phone Service", options=["Yes", "No"])

multipleLines = stl.selectbox(
    label="Multiple Lines", options=["No phone service", "No", "Yes"]
)

internetService = stl.selectbox(
    label="Internet Service", options=["DSL", "fiber Optic", "No"]
)

onlineSecurity = stl.selectbox(
    label="Online Security", options=["No internet service", "No", "Yes"]
)

onlineBackup = stl.selectbox(
    label="Online Backup", options=["Yes", "No", "No internet service"]
)

deviceProtection = stl.selectbox(
    label="Device Protection", options=["Yes", "No", "No internet service"]
)

techSupport = stl.selectbox(
    label="Tech Support", options=["Yes", "No", "No internet service"]
)

streamingTv = stl.selectbox(
    label="Streaming TV", options=["Yes", "No", "No internet service"]
)

streamingMovies = stl.selectbox(
    label="Streaming Movies", options=["Yes", "No", "No internet service"]
)

contract = stl.selectbox(
    label="contract", options=["Month-to-month", "One year", "Two year"]
)

paperlessBilling = stl.selectbox(label="Paperless Billing", options=["Yes", "No"])

paymentMethod = stl.selectbox(
    label="Payment Method",
    options=[
        "Electronic check",
        "Mailed check",
        "Bank transfer (automatic)",
        "Credit card (automatic)",
    ],
)

monthlyCharges = stl.number_input(label="Monthly Charges", min_value=0.0)

totalCharges = stl.number_input(label="Total Charges", min_value=0.0)


if stl.button("Predict"):
    payload = {
        "gender": gender,
        "seniorCitizen": seniorCitizen,
        "partner": partner,
        "dependents": dependents,
        "tenure": tenure,
        "phoneService": phoneService,
        "multipleLines": multipleLines,
        "internetService": internetService,
        "onlineSecurity": onlineSecurity,
        "onlineBackup": onlineBackup,
        "deviceProtection": deviceProtection,
        "techSupport": techSupport,
        "streamingTv": streamingTv,
        "streamingMovies": streamingMovies,
        "contract": contract,
        "paperlessBilling": paperlessBilling,
        "paymentMethod": paymentMethod,
        "monthlyCharges": monthlyCharges,
        "totalCharges": totalCharges,
    }
    try:
        response = requests.post(PREDICT_API, json=payload)

        if response.status_code == 200:
            result = response.json()
            predict_value = result["predict_value"]
            label = "Will Churn 🔴" if predict_value == 1 else "Will not churn 🟢"
            stl.success(f"The Predicted Value: {label}")
        else:
            stl.error(f"API error {response.status_code}: {response.text}")
    except Exception as e:
        stl.error(str(e), icon="🚨")
