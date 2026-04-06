import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW_DATA_PATH = os.path.join(BASE_DIR, "data", "raw", "superstore.csv")


def load_raw_data():
    df = pd.read_csv(RAW_DATA_PATH, encoding="latin1")
    return df


def validate_data(df):
    print("\n--- SHAPE ---")
    print(df.shape)

    print("\n--- COLUMNS ---")
    print(df.columns.tolist())

    print("\n--- MISSING VALUES ---")
    print(df.isnull().sum())

    print("\n--- SAMPLE DATA ---")
    print(df.head())


if __name__ == "__main__":
    df = load_raw_data()
    validate_data(df)