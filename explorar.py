import pandas as pd

df = pd.read_csv("data/application_train.csv")
print(df.shape)
print(df["TARGET"].value_counts(normalize=True))

df["AGE_YEARS"] = (-df["DAYS_BIRTH"] / 365.25).round(1)

colunas = ["TARGET", "AMT_INCOME_TOTAL", "AMT_CREDIT", "AGE_YEARS"]
print(df[colunas].head())
print(df[colunas].describe())
print(df.isna().mean().sort_values(ascending=False).head(10))