
from pathlib import Path
import pandas as pd

# Locate the project folder
project_path = Path(__file__).resolve().parents[1]

# Locate the Guava dataset
guava_path = project_path / "data" / "raw" / "organized_fruit_csvs" / "Guava"

# Find all CSV files
csv_files = list(guava_path.glob("*.csv"))

print("Number of Guava CSV files:", len(csv_files))

# Load the first CSV file
first_file = csv_files[0]
data = pd.read_csv(first_file)

print("\nFirst CSV file:", first_file.name)
print("\nDataset dimensions:", data.shape)

print("\nFirst five rows:")
print(data.head())

print("\nColumn names:")
print(data.columns.tolist())

print("\nNumber of readings:", len(data))

print("\nBrix value:")
print(data["brix_value"].unique())

print("\nMissing values per column:")
print(data.isnull().sum())

spectral_columns = [
    "A", "B", "C", "D", "E", "F",
    "G", "H", "R", "I", "S", "J",
    "T", "U", "V", "W", "K", "L"
]

print("\nSpectral channel statistics:")
print(data[spectral_columns].describe().round(2))
