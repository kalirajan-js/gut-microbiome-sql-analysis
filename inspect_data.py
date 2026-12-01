import pandas as pd 
from pathlib import Path

data = Path("raw_data")
files = list(data.glob("*.tsv"))

print("Total TSV files:", len(files))

for file in files:
    print("\nFILE:", file.name)
    df = pd.read_csv(file, sep = "\t", nrows = 5)

    print("\ncolumn names:")
    print(df.columns.tolist())

    print("\nFirst five records:")
    print(df.to_string(index = False))
    print("\nData types:")
    print(df.dtypes)
