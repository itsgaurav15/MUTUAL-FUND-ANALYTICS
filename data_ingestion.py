import os
try:
    import pandas as pd
except ImportError:
    raise ImportError("The pandas package is required to run this script. Install it with 'pip install pandas'.")

DATA_PATH = r"D:\6th sem\mutual-fund-analytics\dataset"

csv_files = [f for f in os.listdir(DATA_PATH) if f.endswith(".csv")]

print(f"\nTotal CSV Files Found: {len(csv_files)}")

for file in csv_files:
    print("\n" + "=" * 70)
    print(f"FILE: {file}")

    df = pd.read_csv(os.path.join(DATA_PATH, file))

    print("\nShape:")
    print(df.shape)

    print("\nData Types:")
    print(df.dtypes)

    print("\nHead:")
    print(df.head())

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())