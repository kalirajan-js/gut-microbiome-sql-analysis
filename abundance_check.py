import pandas as pd

file = "raw_data/species_associated.tsv"

total_rows = 0

for chunk in pd.read_csv(file, sep = "\t", chunksize = 100000):
    total_rows += len(chunk)

print("Total abundance records:", total_rows)
