from fastapi import FastAPI
from fastapi.responses import JSONResponse
from backend.schema.churn_data_input import ChurnInput
from model.predict import predict, MODEL_VERSION

app = FastAPI()


@app.get("/")
def home():
    return {"Success": True, "Message": "Customer Churn Prediction"}


@app.get("/health")
def check_health():
    return {
        "status": "Running",
        "model_name": "V1",
        "model_version": MODEL_VERSION,
        "data_of_creation": "06/24/2026",
    }


@app.post("/predict")
def predict_model(data: ChurnInput):

    input_data = {
        "gender": data.gender,
        "SeniorCitizen": data.seniorCitizen,
        "Partner": data.partner,
        "Dependents": data.dependents,
        "tenure": data.tenure,
        "PhoneService": data.phoneService,
        "MultipleLines": data.multipleLines,
        "InternetService": data.internetService,
        "OnlineSecurity": data.onlineSecurity,
        "OnlineBackup": data.onlineBackup,
        "DeviceProtection": data.deviceProtection,
        "TechSupport": data.techSupport,
        "StreamingTV": data.streamingTv,
        "StreamingMovies": data.streamingMovies,
        "Contract": data.contract,
        "PaperlessBilling": data.paperlessBilling,
        "PaymentMethod": data.paymentMethod,
        "MonthlyCharges": data.monthlyCharges,
        "TotalCharges": data.totalCharges,
    }

    try:
        result = predict(input_data)

        if result["success"]:
            return JSONResponse(
                status_code=200,
                content={
                    "message": "Predict succesfuly",
                    "predict_value": result["predict_value"],
                },
            )
        else:
            return JSONResponse(
                status_code=500,
                content={"message": f"Prediction failed: {result['error']}"},
            )

    except Exception as e:
        return JSONResponse(
            status_code=500, content={"message": f"There is some error {e}"}
        )
