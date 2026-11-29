
from pathlib import Path
import pandas as pd

# Locate the project directory
project_path = Path(__file__).resolve().parents[1]

# Locate the extracted dataset
dataset_path = project_path / "data" / "raw" / "organized_fruit_csvs"

# Find all fruit CSV files
guava_files = list((dataset_path / "Guava").glob("*.csv"))
mango_files = list((dataset_path / "Mango").glob("*.csv"))

all_files = guava_files + mango_files

print("Guava files:", len(guava_files))
print("Mango files:", len(mango_files))
print("Total fruit CSV files:", len(all_files))

# Load every CSV into one DataFrame
dataframes = []

for file in all_files:
    df = pd.read_csv(file)
    df["source_file"] = file.name
    dataframes.append(df)

all_data = pd.concat(dataframes, ignore_index=True)

print("\nCombined dataset shape:", all_data.shape)
print("\nFirst five rows:")
print(all_data.head())
print("\nDataset summary:")
print("Total rows:", len(all_data))
print("Total columns:", len(all_data.columns))

print("\nNumber of unique fruits:")
print(all_data["sample_id"].nunique())

print("\nNumber of unique varieties:")
print(all_data["variant"].nunique())

print("\nBrix value range:")
print(all_data["brix_value"].min(), "to", all_data["brix_value"].max())

print("\nSubsample count by variety:")
print(all_data.groupby("variant")["source_file"].nunique())

print("\nFruit count by variety:")
print(
    all_data.groupby("variant")["sample_id"].nunique()
)
