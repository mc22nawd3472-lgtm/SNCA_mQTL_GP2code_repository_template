# Quality control

This directory contains QC documentation for the mQTL candidate follow-up analysis.

The key QC criteria are:

- candidate variant must be present in GP2 imputed chromosome 4 metadata;
- minor allele frequency must be at least 0.01;
- imputation R² must be at least 0.80;
- retained variant genotype dosage must be available in the regional raw file;
- clinical association outputs must map to the same GP2 variant ID or genomic position.
