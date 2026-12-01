
# Gut Microbiome Analysis in Type 2 Diabetes

## Objective
To examine gut microbial composition, abundance,
and variability patterns in a T2DM-associated dataset.

## Dataset
Source: GMrepo

- Disease records: 1
- Sample metadata records: 1257
- Species-level summary records: 568

## Methods
1. Data collection from GMrepo.
2. Data cleaning and validation using Python.
3. SQLite database creation.
4. SQL-based data analysis.
5. Statistical analysis of microbial abundance.
6. Visualization using Matplotlib.

## Results
- The database contains 1257 sample metadata records.
- 568 species-level taxon summary records were analysed.
- Highest mean abundance taxon ID: 165179.
- Highest mean abundance: 13.885185.
- Highest variability taxon ID: 165179.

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
