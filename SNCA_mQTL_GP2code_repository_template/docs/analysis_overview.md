# Analysis overview

## Study focus

This workflow follows up SNCA mQTL candidate variants in GP2 Release 11. It is not a full regional scan; it is a focused candidate-variant analysis anchored on variants reported or curated as SNCA mQTL candidates.

## Primary analytic steps

1. Load the candidate mQTL table.
2. Parse CpG and variant genomic coordinates.
3. Summarize candidate variants by CpG site.
4. Read chromosome 4 GP2 pvar metadata.
5. Merge candidates to pvar metadata by variant position.
6. Extract imputation quality metrics from the pvar `INFO` field.
7. Apply MAF and imputation-quality filters.
8. Identify the retained target variant.
9. Extract target genotype dosage from the regional raw file.
10. Fit a logistic regression for PD case-control status.
11. Extract MoCA and age-at-onset results for the same target variant.
12. Export final summary tables and Supplementary Table S1.
13. Create a forest plot summarizing clinical association estimates.

## Primary target variant

```text
rs1246632 / chr4:89822166:T:TC_T
```

## Primary outputs

- mQTL candidate availability summary;
- mQTL-focused PD association result;
- mQTL-focused MoCA association result;
- mQTL-focused age-at-onset association result;
- manuscript-style summary table;
- Supplementary Table S1;
- forest plot.

## Modeling notes

The PD case-control model uses logistic regression:

```text
PD_status ~ genotype_dosage
```

where PD status is mapped from PLINK phenotype coding:

```text
1 = control
2 = Parkinson's disease case
```

The MoCA and age-at-onset results are extracted from previously generated regional SNCA association outputs rather than refit in this notebook.
