import pandas as pd
from pathlib import Path

folder = Path("raw_data")

for file in folder.glob("*.tsv"):
    print("\nChecking:", file.name)

    df = pd.read_csv(file, sep = "\t")

    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicated complete rows:")
    print(df.duplicated().sum())

    print("\ncolumn names:")
    print(df.columns.tolist())

