import sqlite3
import pandas as pd

conn = sqlite3.connect("microbiome.db")

query = """
SELECT
    ncbi_taxon_id,
    taxon_rank_level,
    samples,
    abus_mean,
    abus_median,
    abus_sd
FROM disease_taxon_summary
WHERE taxon_rank_level = 'species'
ORDER BY abus_mean DESC
LIMIT 20;
"""

df = pd.read_sql_query(query, conn)

print("\nTOP 20 BACTERIAL SPECIES IN T2DM")
print(df.to_string(index=False))

df.to_csv("T2DM_top20_species.csv", index=False)

conn.close()

