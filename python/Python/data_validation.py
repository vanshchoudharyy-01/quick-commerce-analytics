from pathlib import Path
import pandas as pd

# ================= PROJECT PATH =================
# File hai: python / Python / data_validation.py
# Isliye parents[2] = Quick Commerce Analytics folder
BASE_DIR = Path(__file__).resolve().parents[2]
DATA_PATH = BASE_DIR / "Data set" / "quick_commerce_data_modified_cleaned.csv"

# ================= LOAD DATASET =================
print("\n" + "=" * 60)
print("      QUICK COMMERCE DATA VALIDATION")
print("=" * 60)

if not DATA_PATH.exists():
    raise FileNotFoundError(
        f"Dataset not found!\nExpected location: {DATA_PATH}"
    )

df = pd.read_csv(DATA_PATH)

print(f"\nDataset Loaded Successfully!")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")
print(f"\nColumns: {list(df.columns)}")
print(f"\nMissing Values:\n{df.isnull().sum()}")
print(f"\nDuplicates: {df.duplicated().sum()}")
print("\nValidation Done!")