import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

RAW_DATA_PATH = os.path.join(BASE_DIR, "data", "raw", "superstore.csv")
PROCESSED_DATA_PATH = os.path.join(BASE_DIR, "data", "processed", "superstore_cleaned.csv")


def load_data():
    return pd.read_csv(RAW_DATA_PATH, encoding="latin1")


def clean_data(df):
    # 1. Standardize column names FIRST
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("-", "_")
    )

    print("Columns after standardization:", df.columns.tolist())  # debug

    # 2. Convert date columns (now safe)
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["ship_date"] = pd.to_datetime(df["ship_date"])

    # 3. Handle missing values
    if "postal_code" in df.columns:
        df["postal_code"] = df["postal_code"].fillna(0)

    # 4. Remove duplicates
    df = df.drop_duplicates()

    # 5. Feature engineering
    df["profit_margin"] = df["profit"] / df["sales"]
    df["processing_days"] = (df["ship_date"] - df["order_date"]).dt.days

    return df


def save_data(df):
    os.makedirs(os.path.dirname(PROCESSED_DATA_PATH), exist_ok=True)
    df.to_csv(PROCESSED_DATA_PATH, index=False)


if __name__ == "__main__":
    df = load_data()
    df = clean_data(df)

    print("Final Shape:", df.shape)

    save_data(df)

    print("Processed dataset saved successfully")