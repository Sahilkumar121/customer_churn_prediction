import os
import subprocess

import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
import seaborn as sns


def clean_terminal():
    if os.name == "nt":
        subprocess.run(["cmd", "/c", "cls"])
    else:
        subprocess.run("clear")


clean_terminal()


df = pd.read_csv("data/churn_data.csv")

print(
    "\n ################################# Top 5 Data ################################# \n"
)
print(df.head())

print(
    "\n ################################# Shape of the Data ################################# \n"
)
print(df.shape)


print(
    "\n ################################# Data INFO ################################# \n"
)
print(df.info())


print(
    "\n ################################# NULL Values ################################# \n"
)
print(df.isnull().sum())


print(
    "\n ################################# Duplicate Values ################################# \n"
)
print(df.duplicated().sum())

# copy of the main data
df_copy = df.copy()

# Drop The customerID - not required
df_copy.drop("customerID", axis=1, inplace=True)
print("\n customerID Column droped \n")


print(
    "\n ################################# Imbalance Data ################################# \n"
)
print(df_copy["Churn"].value_counts())

plt.figure(figsize=(10, 10))
sns.countplot(data=df_copy, x="Churn", stat="percent")
plt.savefig("fig/imbalance.png")


############################################ convert the TotalCharges to float ####################################################
def convert_str_float(data: str) -> float:
    if data == " ":
        return np.nan
    else:
        return float(data)


df_copy["TotalCharges"] = df_copy["TotalCharges"].apply(convert_str_float)

print(df_copy.isnull().sum())

df_copy.dropna(inplace=True)

############################################ Pair Plot ####################################################
plt.figure(figsize=(10, 10))
sns.pairplot(data=df_copy, hue="Churn")
plt.savefig("fig/pairplot.png")

############################################ Numerical and Categorical Columns ####################################################
numerical_column = [
    col for col in df_copy.columns if df_copy[col].dtype in ["int", "float"]
]
categorical_column = [
    col for col in df_copy.columns if df_copy[col].dtype in ["object", "str"]
]

print("Numerical: ")
print(numerical_column)
print("\n categorical: ")
print(categorical_column)
############################################ Numerical scatter plot ####################################################

for i in range(len(numerical_column) - 1):
    for j in range(i + 1, len(numerical_column)):
        plt.figure(figsize=(10, 10))
        sns.scatterplot(
            data=df_copy, x=numerical_column[i], y=numerical_column[j], hue="Churn"
        )
        plt.savefig(f"fig/{numerical_column[i]}_{numerical_column[j]}_scatterplot.png")


############################################ Numerical HeatMap ####################################################
df_corr = df_copy[numerical_column].corr()

plt.figure(figsize=(10, 10))
sns.heatmap(df_corr, annot=True, fmt=".2f", cmap="coolwarm")
plt.savefig("fig/heatmap.png")


df_copy.to_csv("data/cleaned.csv", index=False)
