
from pathlib import Path
import pandas as pd

# Locate project and dataset folders
project_path = Path(__file__).resolve().parents[1]
dataset_path = project_path / "data" / "raw" / "organized_fruit_csvs"

# Define spectral channels
spectral_columns = [
    "A", "B", "C", "D", "E", "F",
    "G", "H", "R", "I", "S", "J",
    "T", "U", "V", "W", "K", "L"
]

# Find all fruit CSV files
all_files = (
    list((dataset_path / "Guava").glob("*.csv"))
    + list((dataset_path / "Mango").glob("*.csv"))
)

processed_data = []

# Process each subsample CSV
for file in all_files:
    df = pd.read_csv(file)

    # Average the 30 spectral readings
    spectral_means = df[spectral_columns].mean()

    # Collect metadata
    row = {
        "source_file": file.name,
        "fruit_id": file.parent.name + "_" + file.name.split("__fruit_")[1].split("__")[0],
        "fruit_type": file.parent.name,
        "variety": df["variant"].iloc[0],
        "brix_value": df["brix_value"].iloc[0],
    }

    # Add averaged spectral measurements
    row.update(spectral_means.to_dict())

    processed_data.append(row)

# Combine all processed subsamples
processed_df = pd.DataFrame(processed_data)

# Save processed dataset
output_path = project_path / "data" / "processed" / "fruit_spectral_data.csv"
processed_df.to_csv(output_path, index=False)

print("Preprocessing complete!")
print("Processed dataset shape:", processed_df.shape)
print("\nFirst five rows:")
print(processed_df.head())

print("\nProcessed dataset summary:")
print("Rows:", len(processed_df))
print("Columns:", len(processed_df.columns))

print("\nUnique fruit ID values:")
print(processed_df["fruit_id"].nunique())

print("\nUnique fruit ID and variety combinations:")
print(
    processed_df[["variety", "fruit_id"]]
    .drop_duplicates()
    .shape[0]
)

print("\nSubsamples per fruit ID:")
print(processed_df.groupby("fruit_id").size().value_counts().sort_index())
