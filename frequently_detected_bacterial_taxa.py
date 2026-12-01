import sqlite3
import pandas as pd

conn = sqlite3.connect("microbiome.db")

query = """
SELECT
    ncbi_taxon_id,
    taxon_rank_level,
    samples,
    abus_mean,
    abus_median
FROM disease_taxon_summary
WHERE taxon_rank_level = 'species'
ORDER BY samples DESC, abus_mean DESC
LIMIT 20;
"""

df = pd.read_sql_query(query, conn)

print("MOST FREQUENTLY DETECTED TAXA")
print(df.to_string(index=False))

df.to_csv("experiment13_frequent_taxa.csv", index=False)

conn.close()
