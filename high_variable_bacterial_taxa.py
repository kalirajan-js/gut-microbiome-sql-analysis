import sqlite3
import pandas as pd

conn = sqlite3.connect("microbiome.db")

query = """
SELECT
    ncbi_taxon_id,
    samples,
    abus_mean,
    abus_sd,
    ROUND(
        100.0 * abus_sd / NULLIF(abus_mean, 0), 2
    ) AS coefficient_of_variation
FROM disease_taxon_summary
WHERE taxon_rank_level = 'species'
  AND abus_mean > 0
ORDER BY coefficient_of_variation DESC
LIMIT 20;
"""

df = pd.read_sql_query(query, conn)

print(df.to_string(index=False))

df.to_csv("experiment12_variability.csv", index=False)

conn.close()
