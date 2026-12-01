
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. SETUP
DB = "microbiome.db"
OUT = Path("final_results")
OUT.mkdir(exist_ok=True)

conn = sqlite3.connect(DB)

# 2. FINAL DATA VALIDATION
print("\n===== FINAL DATA VALIDATION =====")

tables = ["diseases", "samples", "disease_taxon_summary"]

for table in tables:
    count = pd.read_sql_query(
        f"SELECT COUNT(*) AS total FROM {table}", conn
    )["total"][0]
    print(f"{table}: {count} records")

df = pd.read_sql_query("""
SELECT *
FROM disease_taxon_summary
WHERE taxon_rank_level = 'species'
""", conn)

print("\nSpecies records:", len(df))
print("Missing values:\n", df.isnull().sum())
print("Duplicate records:",
      df.duplicated(
          ["disease_id", "ncbi_taxon_id"]
      ).sum())

print("Negative mean abundance:",
      (df["abus_mean"] < 0).sum())

print("\nValidation completed.")

# Save validation results
df.describe().to_csv(OUT / "final_statistics.csv")

# 3. MAIN VISUALIZATIONS

# Graph 1: Top 20 species
top20 = df.nlargest(20, "abus_mean").sort_values("abus_mean")

plt.figure(figsize=(10, 7))
plt.barh(top20["ncbi_taxon_id"].astype(str),
         top20["abus_mean"])
plt.xlabel("Mean abundance")
plt.ylabel("NCBI Taxon ID")
plt.title("Top 20 Species in T2DM Dataset")
plt.tight_layout()
plt.savefig(OUT / "top20_species.png", dpi=300)
plt.close()

# Graph 2: Mean vs Median
plt.figure(figsize=(7, 5))
plt.scatter(df["abus_mean"], df["abus_median"])
plt.xlabel("Mean abundance")
plt.ylabel("Median abundance")
plt.title("Mean vs Median Species Abundance")
plt.tight_layout()
plt.savefig(OUT / "mean_median.png", dpi=300)
plt.close()

# Graph 3: Top 20 variable species
variable = df.nlargest(20, "abus_sd").sort_values("abus_sd")

plt.figure(figsize=(10, 7))
plt.barh(variable["ncbi_taxon_id"].astype(str),
         variable["abus_sd"])
plt.xlabel("Standard deviation")
plt.ylabel("NCBI Taxon ID")
plt.title("Top 20 Variable Species")
plt.tight_layout()
plt.savefig(OUT / "species_variability.png", dpi=300)
plt.close()

# Save consolidated results
df.to_csv(OUT / "final_species_data.csv", index=False)

# 4. AUTOMATIC PROJECT REPORT
sample_count = pd.read_sql_query(
    "SELECT COUNT(*) AS n FROM samples", conn
)["n"][0]

disease_count = pd.read_sql_query(
    "SELECT COUNT(*) AS n FROM diseases", conn
)["n"][0]

species_count = len(df)
top_species = df.loc[df["abus_mean"].idxmax()]
variable_species = df.loc[df["abus_sd"].idxmax()]

report = f"""
# Gut Microbiome Analysis in Type 2 Diabetes

## Objective
To examine gut microbial composition, abundance,
and variability patterns in a T2DM-associated dataset.

## Dataset
Source: GMrepo

- Disease records: {disease_count}
- Sample metadata records: {sample_count}
- Species-level summary records: {species_count}

## Methods
1. Data collection from GMrepo.
2. Data cleaning and validation using Python.
3. SQLite database creation.
4. SQL-based data analysis.
5. Statistical analysis of microbial abundance.
6. Visualization using Matplotlib.

## Results
- The database contains {sample_count} sample metadata records.
- {species_count} species-level taxon summary records were analysed.
- Highest mean abundance taxon ID: {top_species['ncbi_taxon_id']}.
- Highest mean abundance: {top_species['abus_mean']:.6f}.
- Highest variability taxon ID: {variable_species['ncbi_taxon_id']}.

## Biological Interpretation
The analysis describes the microbial composition and
abundance variability represented in the T2DM-associated dataset.

Differences between mean and median abundance may indicate
variation in the distribution of microbial abundance.

Higher standard deviation indicates greater variability
in the reported abundance values.

These findings describe the dataset and do not establish
that a particular microorganism causes Type 2 diabetes.

## Limitations
- The analysis uses disease-associated summary data.
- A healthy control comparison was not performed.
- The results cannot establish causation.
- Taxon IDs require NCBI identification for biological names.

## Conclusion
This project demonstrates the application of Python,
SQLite, SQL queries and statistical visualization
to gut microbiome data analysis.
"""

(OUT / "PROJECT_REPORT.md").write_text(report)

# 5. GITHUB README
readme = """
# Gut Microbiome SQL Analysis – T2DM

## Overview
Analysis of gut microbial composition and abundance
patterns in a Type 2 Diabetes-associated GMrepo dataset.

## Tools
- Python
- SQLite
- SQL
- Pandas
- Matplotlib

## Workflow
1. Dataset collection
2. Data cleaning
3. Database creation
4. SQL data loading
5. Data validation
6. Statistical analysis
7. Data visualization
8. Biological interpretation

## Main Outputs
- Top 20 species abundance graph
- Mean vs median abundance graph
- Species variability graph
- Final statistics
- Project report

## Data Source
GMrepo – Gut Microbiota Repository

## Limitations
This is a descriptive analysis of T2DM-associated
microbiome data. It does not establish causation
or demonstrate differences from healthy controls.

## Reproducibility
Run the Python scripts in sequence using the
provided dataset and SQLite database.
"""

Path("README.md").write_text(readme)

conn.close()

print("\n===== FINAL MODULE COMPLETED =====")
print("Validation completed.")
print("Visualizations generated.")
print("Project report created.")
print("GitHub README created.")
print("All final outputs saved in:", OUT)
