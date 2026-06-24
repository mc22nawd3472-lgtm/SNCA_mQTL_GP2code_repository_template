# SOP: Reproducible analysis

## Purpose

Standardize how the SNCA mQTL candidate follow-up analysis is run and reviewed.

## Procedure

1. Create the conda environment from `environment.yml`.
2. Confirm access to the approved GP2 analysis workspace.
3. Copy `scripts/config_template.py` to `scripts/config.py` and update local paths.
4. Run the notebook from top to bottom without manual cell skipping.
5. Confirm that all expected outputs are generated.
6. Move approved outputs into `results/tables/` and `results/figures/`.
7. Clear notebook outputs before committing.
8. Commit code and documentation changes together when output names or assumptions change.

## Minimum reproducibility record

Each analysis update should document:

- GP2 release version;
- ancestry subset;
- candidate source file version;
- QC thresholds;
- target variant ID;
- regression model specification;
- output file names and dates.
