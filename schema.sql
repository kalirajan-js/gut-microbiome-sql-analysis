
PRAGMA foreign_keys = ON;

-- 1. Disease information
CREATE TABLE IF NOT EXISTS diseases (
    disease_id TEXT PRIMARY KEY,
    disease_name TEXT
);

-- 2. Sample metadata
CREATE TABLE IF NOT EXISTS samples (
    run_id TEXT PRIMARY KEY,
    project_id TEXT,
    disease_id TEXT,
    sample_id TEXT,
    host_age REAL,
    sex TEXT,
    bmi REAL,
    country TEXT,
    experiment_type TEXT,
    instrument_model TEXT,
    nr_reads_sequenced REAL,

    FOREIGN KEY (disease_id)
        REFERENCES diseases(disease_id)
);

-- 3. Disease-level bacterial summary
CREATE TABLE IF NOT EXISTS disease_taxon_summary (
    disease_id TEXT NOT NULL,
    taxon_rank_level TEXT NOT NULL,
    ncbi_taxon_id INTEGER NOT NULL,
    samples INTEGER,
    abus_mean REAL,
    abus_median REAL,
    abus_sd REAL,

    PRIMARY KEY (
        disease_id,
        taxon_rank_level,
        ncbi_taxon_id
    ),

    FOREIGN KEY (disease_id)
        REFERENCES diseases(disease_id)
);

-- Indexes
CREATE INDEX IF NOT EXISTS idx_samples_disease
ON samples(disease_id);

CREATE INDEX IF NOT EXISTS idx_summary_taxon
ON disease_taxon_summary(ncbi_taxon_id);

