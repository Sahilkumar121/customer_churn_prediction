import pandas as pd
import joblib

with open("model/model.joblib", "rb") as file:
    bundle = joblib.load(file)
    model = bundle["model"]
    transformer = bundle["transformer"]

MODEL_VERSION = "1.0.0"


def predict(data: dict):

    try:
        input_data_df = pd.DataFrame([data])
        input_data_df_transformed = transformer.transform(input_data_df)
        predict_value = model.predict(input_data_df_transformed)

        return {"success": True, "predict_value": int(predict_value[0])}
    except Exception as e:
        return {"success": False, "error": str(e)}
