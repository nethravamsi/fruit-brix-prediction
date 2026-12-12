
from pathlib import Path

import joblib
import numpy as np
import pandas as pd


# Project paths
PROJECT_PATH = Path(__file__).resolve().parents[1]

MODEL_PATH = PROJECT_PATH / "models" / "final_brix_models.joblib"

REFERENCE_PATH = (
    PROJECT_PATH
    / "data"
    / "raw"
    / "organized_fruit_csvs"
    / "reference"
)

# Spectral channels
SPECTRAL_COLUMNS = [
    "A", "B", "C", "D", "E", "F",
    "G", "H", "R", "I", "S", "J",
    "T", "U", "V", "W", "K", "L"
]


def load_reference_data():

    records = []

    for file in sorted(REFERENCE_PATH.glob("white_*.csv")):

        df = pd.read_csv(file)

        record = {
            "reference_file": file.name,
            "device_id": df["device_id"].iloc[0],
            "channel_id": df["channel_id"].iloc[0],
            "received_at": pd.to_datetime(
                df["received_at"].iloc[0], utc=True
            )
        }

        for channel in SPECTRAL_COLUMNS:
            record[channel] = df[channel].mean()

        records.append(record)

    if not records:
        raise FileNotFoundError("No white reference files found.")

    return pd.DataFrame(records)


def preprocess_new_fruit(file_path):

    fruit_df = pd.read_csv(file_path)

    required = (
        SPECTRAL_COLUMNS
        + ["device_id", "channel_id", "received_at"]
    )

    missing = [col for col in required if col not in fruit_df.columns]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    if fruit_df.empty:
        raise ValueError("The input CSV contains no measurements.")

    device_id = fruit_df["device_id"].iloc[0]
    channel_id = fruit_df["channel_id"].iloc[0]

    received_at = pd.to_datetime(
        fruit_df["received_at"], utc=True
    ).max()

    references = load_reference_data()

    eligible = references[
        (references["device_id"] == device_id)
        & (references["channel_id"] == channel_id)
        & (references["received_at"] <= received_at)
    ].sort_values("received_at")

    if eligible.empty:
        raise ValueError("No eligible white reference found.")

    white = eligible.iloc[-1]

    raw_means = fruit_df[SPECTRAL_COLUMNS].mean()

    corrected = {}

    for channel in SPECTRAL_COLUMNS:

        intensity = raw_means[channel]
        white_value = white[channel]

        if (
            pd.isna(intensity)
            or pd.isna(white_value)
            or intensity <= 0
            or white_value <= 0
        ):
            raise ValueError(
                f"Invalid spectral measurement for channel {channel}"
            )

        corrected[f"white_corr_{channel}"] = (
            -np.log10(intensity / white_value)
        )

    return pd.DataFrame([corrected])


def predict_from_raw_csv(file_path, fruit_type, variety):

    if fruit_type not in ["Guava", "Mango"]:
        raise ValueError("Fruit type must be Guava or Mango.")

    if fruit_type == "Guava":
        if variety == "Red guava":
            model_variety = "Red guava"
        elif variety == "White guava":
            model_variety = "White guava"
        else:
            model_variety = "Other"

    else:
        if variety == "Neelam":
            model_variety = "Neelam"
        elif variety == "Totapuri":
            model_variety = "Totapuri"
        else:
            model_variety = "Other"

    corrected_data = preprocess_new_fruit(file_path)

    model_package = joblib.load(MODEL_PATH)

    input_data = corrected_data.copy()
    input_data[model_package["variety_column"]] = model_variety

    model = model_package["models"][fruit_type]

    prediction = model.predict(input_data)

    return float(np.asarray(prediction).ravel()[0])
if __name__ == "__main__":

    import argparse

    parser = argparse.ArgumentParser(
        description="Predict fruit Brix from raw spectral measurements."
    )

    parser.add_argument("--file", required=True)
    parser.add_argument("--fruit", required=True)
    parser.add_argument("--variety", required=True)

    args = parser.parse_args()

    result = predict_from_raw_csv(
        file_path=args.file,
        fruit_type=args.fruit,
        variety=args.variety
    )

    print(f"Predicted Brix: {result:.3f}")