# 📉 Customer Churn Prediction

A production-ready machine learning system that predicts whether a telecom customer will churn, built with **FastAPI**, **Streamlit**, and **scikit-learn**.

---

## 🚀 Demo

| Streamlit Frontend                         | FastAPI Swagger UI                 |
| ------------------------------------------ | ---------------------------------- |
| Interactive form to enter customer details | Auto-generated API docs at `/docs` |

---

## 🧠 How It Works

```
Customer Data (Streamlit Form)
        ↓
FastAPI /predict endpoint
        ↓
OrdinalEncoder + StandardScaler (ColumnTransformer)
        ↓
Random Forest Classifier (tuned via GridSearchCV + SMOTE)
        ↓
Prediction: Will Churn 🔴 / Will Not Churn 🟢
```

---

## 🗂️ Project Structure

```
customer_churn/
│
├── backend/
│   ├── schema/
│   │   ├── __init__.py
│   │   └── churn_data_input.py     # Pydantic input validation schema
│   ├── __init__.py
│   └── app.py                      # FastAPI app & routes
│
├── data/
│   ├── churn_data.csv              # Raw dataset
│   └── cleaned.csv                 # Cleaned dataset (output of eda.py)
│
├── fig/                            # EDA visualizations
│   ├── heatmap.png
│   ├── imbalance.png
│   ├── pairplot.png
│   └── ...
│
├── frontend/
│   └── home.py                     # Streamlit UI
│
├── model/
│   ├── __init__.py
│   ├── model.joblib                # Saved transformer + model bundle
│   └── predict.py                  # Prediction logic
│
├── notebooks/
│   ├── eda.py                      # Exploratory Data Analysis
│   └── model.py                    # Model training & saving
│
└── README.md
```

---

## ⚙️ Tech Stack

| Layer                  | Technology                         |
| ---------------------- | ---------------------------------- |
| **Language**           | Python 3.14                        |
| **API**                | FastAPI + Uvicorn                  |
| **Frontend**           | Streamlit                          |
| **ML**                 | scikit-learn, imbalanced-learn     |
| **Model**              | Random Forest (GridSearchCV tuned) |
| **Imbalance Handling** | SMOTE                              |
| **Preprocessing**      | OrdinalEncoder, StandardScaler     |
| **Serialization**      | joblib                             |
| **Validation**         | Pydantic v2                        |
| **Package Manager**    | uv                                 |

---

## 🛠️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/customer-churn.git
cd customer-churn
```

### 2. Install uv (if not already installed)

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
source ~/.bashrc
```

### 3. Create virtual environment & install dependencies

```bash
uv venv
source .venv/bin/activate

uv pip install fastapi uvicorn streamlit scikit-learn imbalanced-learn pandas numpy joblib pydantic
```

---

## 🏋️ Train the Model

### Step 1 — Run EDA (generates `cleaned.csv` and figures)

```bash
python notebooks/eda.py
```

### Step 2 — Train and save the model

```bash
python notebooks/model.py
```

This will output:

```
Best parameters: {'criterion': '...', 'max_depth': ..., 'max_features': '...'}
Best score: 0.xx
Accuracy score: 0.xx
Precision score: 0.xx
```

And save `model/model.joblib` containing both the transformer and the trained model.

---

## ▶️ Running the App

### Start the FastAPI backend

```bash
PYTHONPATH=. uvicorn backend.app:app --reload
```

API will be available at:

- **Base URL:** `http://localhost:8000`
- **Swagger UI:** `http://localhost:8000/docs`
- **Health check:** `http://localhost:8000/health`

### Start the Streamlit frontend

```bash
streamlit run frontend/home.py
```

Frontend will be available at `http://localhost:8501`

---

## 📡 API Endpoints

### `GET /`

Health check — returns service info.

```json
{ "success": true, "message": "Customer Churn Prediction" }
```

### `GET /health`

Returns model version and status.

```json
{
  "status": "running",
  "model_name": "V1",
  "model_version": "1.0.0",
  "date_of_creation": "06/24/2026"
}
```

### `POST /predict`

Predicts churn for a given customer.

**Request body:**

```json
{
  "gender": "Male",
  "seniorCitizen": 0,
  "partner": "Yes",
  "dependents": "No",
  "tenure": 12,
  "phoneService": "Yes",
  "multipleLines": "No",
  "internetService": "DSL",
  "onlineSecurity": "Yes",
  "onlineBackup": "No",
  "deviceProtection": "No",
  "techSupport": "No",
  "streamingTv": "No",
  "streamingMovies": "No",
  "contract": "Month-to-month",
  "paperlessBilling": "Yes",
  "paymentMethod": "Electronic check",
  "monthlyCharges": 55.0,
  "totalCharges": 660.0
}
```

**Response:**

```json
{
  "message": "Prediction successful",
  "predict_value": 1
}
```

`predict_value` is `1` (Will Churn) or `0` (Will Not Churn).

---

## 🔬 Model Details

### Dataset

- **Source:** Telecom customer churn dataset
- **Target:** `Churn` (Yes / No → 1 / 0)
- **Features:** 19 customer attributes (demographics, services, billing)

### Preprocessing

- Dropped `customerID` (non-informative)
- Converted `TotalCharges` from string to float
- Dropped rows with null values
- **Categorical features** → `OrdinalEncoder`
- **Numerical features** (`tenure`, `MonthlyCharges`, `TotalCharges`) → `StandardScaler`

### Class Imbalance

Handled using **SMOTE** (Synthetic Minority Over-sampling Technique) on the training set.

### Model Selection

`GridSearchCV` with `StratifiedKFold (n_splits=5)` over:

| Parameter      | Values Searched               |
| -------------- | ----------------------------- |
| `criterion`    | `gini`, `entropy`, `log_loss` |
| `max_depth`    | `2–10`, `None`                |
| `max_features` | `sqrt`, `log2`, `None`        |

Final model: **Random Forest Classifier** with best hyperparameters.

---

## 📊 EDA Outputs

Exploratory analysis generates the following visualizations saved in `fig/`:

- `imbalance.png` — class distribution of churn
- `pairplot.png` — pairwise feature relationships colored by churn
- `heatmap.png` — correlation heatmap of numerical features
- Scatter plots for all numerical feature pairs

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m 'Add your feature'`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

## 👤 Author

**Sahil**

- GitHub: [@your-username](https://github.com/your-username)

---

> Built with ❤️ using FastAPI, Streamlit, and scikit-learn
