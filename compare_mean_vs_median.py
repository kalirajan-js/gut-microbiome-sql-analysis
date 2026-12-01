import sqlite3
import pandas as pd

conn = sqlite3.connect("microbiome.db")

query = """
SELECT
    ncbi_taxon_id,
    samples,
    abus_mean,
    abus_median,
    ROUND(abus_mean - abus_median, 4) AS difference
FROM disease_taxon_summary
WHERE taxon_rank_level = 'species'
ORDER BY ABS(abus_mean - abus_median) DESC
LIMIT 20;
"""

df = pd.read_sql_query(query, conn)

print(df.to_string(index=False))

df.to_csv("experiment11_mean_median.csv", index=False)

conn.close()
