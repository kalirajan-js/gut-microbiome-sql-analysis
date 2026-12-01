
import pandas as pd
import sqlite3

# =====================================
# 1. FILE PATHS
# =====================================

metadata_file = "raw_data/metadata.tsv"
summary_file = "raw_data/species_associated.tsv"
database_file = "microbiome.db"

# =====================================
# 2. READ GMREPO FILES
# =====================================

print("Reading GMrepo files...")

metadata = pd.read_csv(metadata_file, sep="\t")
summary = pd.read_csv(summary_file, sep="\t")

metadata.columns = metadata.columns.str.strip()
summary.columns = summary.columns.str.strip()

# =====================================
# 3. CHECK REQUIRED COLUMNS
# =====================================

metadata_required = [
    "project_id", "run_id", "disease", "phenotype",
    "sample_id", "host_age", "sex", "BMI",
    "country", "experiment_type", "instrument_model",
    "nr_reads_sequenced"
]

summary_required = [
    "disease", "taxon_rank_level", "ncbi_taxon_id",
    "samples", "abus_mean", "abus_median", "abus_sd"
]

for col in metadata_required:
    if col not in metadata.columns:
        raise ValueError(f"Missing metadata column: {col}")

for col in summary_required:
    if col not in summary.columns:
        raise ValueError(f"Missing summary column: {col}")

print("Column verification successful.")

# =====================================
# 4. PREPARE METADATA
# =====================================

metadata = metadata[metadata_required].copy()

metadata = metadata.rename(columns={
    "disease": "disease_id",
    "BMI": "bmi"
})

# Clean identifiers
for col in ["run_id", "project_id", "disease_id",
            "sample_id", "phenotype"]:
    metadata[col] = metadata[col].astype("string").str.strip()

# Convert numerical columns
for col in ["host_age", "bmi", "nr_reads_sequenced"]:
    metadata[col] = pd.to_numeric(
        metadata[col], errors="coerce"
    )

# Remove records without run IDs
metadata = metadata.dropna(subset=["run_id"])
metadata = metadata[metadata["run_id"] != ""]

# Stop if run IDs are duplicated
if metadata["run_id"].duplicated().any():
    raise ValueError("Duplicate run IDs found.")

print("Metadata prepared:", len(metadata))

# =====================================
# 5. CREATE DISEASE TABLE DATA
# =====================================

metadata_diseases = metadata[
    ["disease_id", "phenotype"]
].rename(columns={
    "phenotype": "disease_name"
})

summary_diseases = summary[["disease"]].copy()

summary_diseases = summary_diseases.rename(columns={
    "disease": "disease_id"
})

summary_diseases["disease_name"] = pd.NA

diseases = pd.concat(
    [metadata_diseases, summary_diseases],
    ignore_index=True
)

diseases["disease_id"] = (
    diseases["disease_id"].astype("string").str.strip()
)

diseases = diseases.dropna(subset=["disease_id"])
diseases = diseases[diseases["disease_id"] != ""]

diseases = (
    diseases.groupby("disease_id")["disease_name"]
    .agg(lambda x: next(
        (v for v in x if pd.notna(v) and str(v).strip()),
        None
    ))
    .reset_index()
)

print("Disease records prepared:", len(diseases))

# =====================================
# 6. PREPARE SAMPLE TABLE
# =====================================

# IMPORTANT:
# phenotype belongs in diseases,
# NOT in samples.

samples = metadata.drop(columns=["phenotype"]).copy()

print("Sample records prepared:", len(samples))

# =====================================
# 7. PREPARE TAXON SUMMARY
# =====================================

summary = summary.rename(columns={
    "disease": "disease_id"
}).copy()

summary["disease_id"] = (
    summary["disease_id"].astype("string").str.strip()
)

summary["taxon_rank_level"] = (
    summary["taxon_rank_level"].astype("string").str.strip()
)

summary["ncbi_taxon_id"] = pd.to_numeric(
    summary["ncbi_taxon_id"], errors="coerce"
)

summary["samples"] = pd.to_numeric(
    summary["samples"], errors="coerce"
)

for col in ["abus_mean", "abus_median", "abus_sd"]:
    summary[col] = pd.to_numeric(
        summary[col], errors="coerce"
    )

summary = summary.dropna(
    subset=["disease_id", "taxon_rank_level", "ncbi_taxon_id"]
)

summary["ncbi_taxon_id"] = summary["ncbi_taxon_id"].astype("int64")

summary = summary[[
    "disease_id", "taxon_rank_level", "ncbi_taxon_id",
    "samples", "abus_mean", "abus_median", "abus_sd"
]]

# Detect duplicate primary keys
keys = ["disease_id", "taxon_rank_level", "ncbi_taxon_id"]

if summary.duplicated(subset=keys).any():
    raise ValueError("Duplicate disease-taxon records found.")

print("Taxon summary prepared:", len(summary))

# =====================================
# 8. CONNECT TO SQLITE
# =====================================

connection = sqlite3.connect(database_file)
connection.execute("PRAGMA foreign_keys = ON")

try:

    # Check the actual database schema
    expected = {
        "samples": {
            "run_id", "project_id", "disease_id",
            "sample_id", "host_age", "sex", "bmi",
            "country", "experiment_type",
            "instrument_model", "nr_reads_sequenced"
        },
        "diseases": {"disease_id", "disease_name"},
        "disease_taxon_summary": {
            "disease_id", "taxon_rank_level",
            "ncbi_taxon_id", "samples",
            "abus_mean", "abus_median", "abus_sd"
        }
    }

    for table, required in expected.items():
        actual = {
            row[1] for row in connection.execute(
                f"PRAGMA table_info({table})"
            ).fetchall()
        }

        if not actual:
            raise ValueError(f"Table {table} does not exist.")

        missing = required - actual

        if missing:
            raise ValueError(
                f"Schema mismatch in {table}: {missing}"
            )

    # Insert in foreign-key order
    diseases.to_sql(
        "diseases", connection,
        if_exists="append", index=False
    )

    samples.to_sql(
        "samples", connection,
        if_exists="append", index=False
    )

    summary.to_sql(
        "disease_taxon_summary", connection,
        if_exists="append", index=False
    )

    # Validate foreign keys
    errors = connection.execute(
        "PRAGMA foreign_key_check"
    ).fetchall()

    if errors:
        raise ValueError(f"Foreign key errors: {errors}")

    connection.commit()

    print("\nDATABASE LOADING SUCCESSFUL")

    for table in expected:
        count = connection.execute(
            f"SELECT COUNT(*) FROM {table}"
        ).fetchone()[0]

        print(table, "=", count)

except Exception:
    connection.rollback()
    raise

finally:
    connection.close()
