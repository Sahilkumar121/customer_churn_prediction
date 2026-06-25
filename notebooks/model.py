import os
import subprocess

import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OrdinalEncoder, LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, precision_score, confusion_matrix
from imblearn.over_sampling import SMOTE

import joblib


def clean_terminal():
    if os.name == "nt":
        subprocess.run(["cmd", "/c", "cls"])
    else:
        subprocess.run("clear")


clean_terminal()


df = pd.read_csv("data/cleaned.csv")

print(
    "\n ################################# Top 5 Data ################################# \n"
)
print(df.head())


print(
    "\n ################################# Shape of the Data ################################# \n"
)
print(df.shape)


############################################ Idependent and Dependent Features ####################################################
X = df.drop("Churn", axis=1)
y = df["Churn"]

y = LabelEncoder().fit_transform(y)

############################################ Train Test Split ####################################################
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

transformer = ColumnTransformer(
    transformers=[
        (
            "oe",
            OrdinalEncoder(),
            [
                "gender",
                "Partner",
                "Dependents",
                "PhoneService",
                "MultipleLines",
                "InternetService",
                "OnlineSecurity",
                "OnlineBackup",
                "DeviceProtection",
                "TechSupport",
                "StreamingTV",
                "StreamingMovies",
                "Contract",
                "PaperlessBilling",
                "PaymentMethod",
            ],
        ),
        ("scaler", StandardScaler(), ["tenure", "MonthlyCharges", "TotalCharges"]),
    ],
    remainder="passthrough",
)


# ############################################# Logistic Regression Uing Class weight ############################################
# lr = LogisticRegression(class_weight="balanced")


# pipeline_lr = Pipeline(
#     steps=[("transformed", transformer), ("classifier", lr)], verbose=True
# )
# pipeline_lr.fit(X_train, y_train)

# y_pred_lr = pipeline_lr.predict(X_test)

# ############################################ Ramdom Forest using Classs weight #####################################
# rf = RandomForestClassifier(class_weight="balanced")

# pipeline_rf = Pipeline(
#     steps=[("transformed", transformer), ("classifier", rf)], verbose=True
# )
# pipeline_rf.fit(X_train, y_train)

# y_pred_rf = pipeline_rf.predict(X_test)

# print(
#     "\n ############################################### Performance Using Class Weight ############################################### \n"
# )

# print(
#     "############################## Logistic Regression ##############################"
# )
# print(f"Accuracy score: {accuracy_score(y_test, y_pred_lr)}")
# print(f"Precision score: {precision_score(y_test, y_pred_lr)}")
# print(f"Confusion matrix: ")
# print(confusion_matrix(y_test, y_pred_lr))


# print("############################## Random Forest ##############################")
# print(f"Accuracy score: {accuracy_score(y_test, y_pred_rf)}")
# print(f"Precision score: {precision_score(y_test, y_pred_rf)}")
# print(f"Confusion matrix: ")
# print(confusion_matrix(y_test, y_pred_rf))


X_train_transformed = transformer.fit_transform(X_train)
X_test_transformed = transformer.transform(X_test)

sm = SMOTE(sampling_strategy="minority", random_state=42)

result = sm.fit_resample(X_train_transformed, y_train)
X_train_resampled = result[0]
y_train_resampled = result[1]


# ############################################# Logistic Regression Uing SMOTE ############################################
# lr = LogisticRegression(class_weight="balanced")
# lr.fit(X_train_resampled, y_train_resample)

# y_pred_lr = lr.predict(X_test_transformed)

# ############################################ Ramdom Forest using SMOTE #####################################
# rf = RandomForestClassifier(class_weight="balanced")
# rf.fit(X_train_resampled, y_train_resample)

# y_pred_rf = rf.predict(X_test_transformed)


# print(
#     "\n ############################################### Performance Using SMOTE ############################################### \n"
# )

# print(
#     "############################## Logistic Regression ##############################"
# )
# print(f"Accuracy score: {accuracy_score(y_test, y_pred_lr)}")
# print(f"Precision score: {precision_score(y_test, y_pred_lr)}")
# print(f"Confusion matrix: ")
# print(confusion_matrix(y_test, y_pred_lr))


# print(
#     "############################## Random Forest using SMOTE ##############################"
# )
# print(f"Accuracy score: {accuracy_score(y_test, y_pred_rf)}")
# print(f"Precision score: {precision_score(y_test, y_pred_rf)}")
# print(f"Confusion matrix: ")
# print(confusion_matrix(y_test, y_pred_rf))


parameters = {
    "criterion": ["gini", "entropy", "log_loss"],
    "max_depth": [2, 3, 4, 5, 6, 7, 8, 9, 10, None],
    "max_features": ["sqrt", "log2", None],
}

folds = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

grid_search = GridSearchCV(
    estimator=RandomForestClassifier(n_jobs=-1, verbose=1, random_state=42),
    param_grid=parameters,
    cv=folds,
    scoring="accuracy",
)
grid_search.fit(pd.DataFrame(X_train_resampled), y_train_resampled)


y_pred = grid_search.predict(np.array(X_test_transformed))


print(f"Best parameters: {grid_search.best_params_}")
print(f"Best score: {grid_search.best_score_}")
print(f"Accuracy score: {accuracy_score(y_test, y_pred)}")
print(f"Precision score: {precision_score(y_test, y_pred)}")
print(f"Confusion matrix: ")
print(confusion_matrix(y_test, y_pred))

model_bundle = {"transformer": transformer, "model": grid_search.best_estimator_}

with open("model/model.joblib", "wb") as file:
    joblib.dump(model_bundle, file)
