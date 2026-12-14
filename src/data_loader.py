import pandas as pd
import numpy as np

def load_dataset(path):
    df = pd.read_csv(path)

    print("Dataset shape:", df.shape)
    print(df.head())
    print(df.isnull().sum())

    df = df.dropna(subset=["question", "answer"])

    df = df.drop_duplicates(
        subset=["question", "answer"]
    )

    df["question"] = df["question"].astype(str).str.strip()
    df["answer"] = df["answer"].astype(str).str.strip()

    return df






df = load_dataset("data/faq_data_cleaned.csv")

print(df.head())
print(df.shape)
