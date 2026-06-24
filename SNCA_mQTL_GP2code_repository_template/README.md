# SNCA mQTL Candidate Variant Follow-up in GP2 Release 11

`GP2 Open Science`

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](environment.yml)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange.svg)](notebooks/01_SNCA_mQTL_candidate_followup.ipynb)

Last updated: June 2026

## Summary

This repository contains code and documentation for an **SNCA mQTL candidate variant follow-up analysis** using GP2 Release 11 data.

The workflow starts from a curated table of SNCA methylation quantitative trait locus (mQTL) candidate variants and evaluates whether those candidates are available, well-imputed, and analytically usable in GP2 European-ancestry imputed genotype data. The final analytic focus is the retained SNCA mQTL variant **rs1246632** / `chr4:89822166:T:TC`, linked to CpG site `chr4:89828080`.

The analysis generates reproducible outputs for:

1. parsing SNCA mQTL candidate coordinates from a curated source table;
2. summarizing candidate variants by CpG site;
3. matching candidate variants to GP2 chromosome 4 imputed metadata;
4. applying variant-level quality-control thresholds;
5. extracting the target mQTL genotype dosage from the regional GP2 raw file;
6. testing association with Parkinson’s disease case-control status;
7. integrating MoCA and age-at-onset association results from prior regional SNCA analyses;
8. producing a compact manuscript-style results table and a forest plot;
9. generating Supplementary Table S1 describing candidate availability and QC status.

Individual-level genetic and clinical data are **not included** in this repository.

## Data statement

The workflow is designed for use with controlled-access GP2 data. GP2 genotype and clinical data should only be accessed within an approved GP2/AMP-PD analysis environment and under the applicable Data Use Agreement.

This repository provides code, documentation, expected file structure, and reproducibility scaffolding. It does not distribute:

- individual-level genotype files;
- phenotype or clinical records;
- controlled-access GP2 release files;
- raw PLINK, pvar, pgen, psam, or dosage data;
- intermediate tables that could expose participant-level information.

Only non-sensitive, approved summary outputs should be committed to `results/`.

## Repository orientation

```text
SNCA_mQTL_GP2code_repository/
├── data/
│   ├── raw/                 # controlled-access inputs; not committed
│   ├── interim/             # temporary intermediate files; not committed
│   ├── processed/           # approved derived tables only
│   └── external/            # public or manuscript-curated candidate tables
├── docs/
│   ├── analysis_overview.md
│   ├── data_access.md
│   ├── file_manifest.md
│   ├── repository_tree.md
│   └── results_dictionary.md
├── notebooks/
│   ├── 01_SNCA_mQTL_candidate_followup.ipynb
│   └── README.md
├── qc/
│   ├── README.md
│   └── variant_qc_plan.md
├── redcap/
│   └── README.md
├── scripts/
│   ├── README.md
│   ├── config_template.py
│   ├── run_plink_extract_mqtl.sh
│   └── snca_mqtl_utils.py
├── sops/
│   ├── SOP_data_handling.md
│   └── SOP_reproducible_analysis.md
├── results/
│   ├── tables/
│   └── figures/
├── .github/workflows/lint.yml
├── .gitignore
├── CITATION.cff
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── environment.yml
└── requirements.txt
```

## Analysis notebook

| Directory | Notebook | Purpose |
|---|---|---|
| `notebooks/` | `01_SNCA_mQTL_candidate_followup.ipynb` | Main mQTL-focused workflow. It maps SNCA mQTL candidates to GP2 Release 11 imputed metadata, applies QC filters, extracts the retained target genotype, runs the PD association test, integrates MoCA and age-at-onset results, and creates final tables and figures. |

## Core workflow

1. **Inspect the working directory.** Confirm that the candidate mQTL table and GP2-derived files are available.
2. **Load the SNCA mQTL candidate table.** Parse rsIDs, CpG coordinates, variant coordinates, mQTL p-values, and mQTL effect estimates.
3. **Summarize candidate variants by CpG site.** Generate CpG-level counts and strongest mQTL evidence.
4. **Load GP2 chromosome 4 imputed metadata.** Read the Release 11 European-ancestry `.pvar` file.
5. **Load regional SNCA QC metadata.** Confirm required fields: position, GP2 variant ID, alleles, MAF, R², and allele frequency.
6. **Match candidate variants to GP2 metadata.** Identify candidates present in the complete imputed pvar and candidates retained after QC.
7. **Apply QC thresholds.** Retain variants with MAF ≥ 0.01 and imputation R² ≥ 0.80.
8. **Extract target genotype dosage.** Pull `chr4:89822166:T:TC_T` from the regional raw genotype matrix.
9. **Run PD association analysis.** Fit logistic regression for PD case-control status using genotype dosage.
10. **Integrate clinical outputs.** Extract the same target variant from MoCA and age-at-onset association outputs.
11. **Generate manuscript outputs.** Export summary tables, Supplementary Table S1, and a forest plot.

## Expected inputs

The notebook expects the following local or GP2-environment files. Exact paths can be adapted in the notebook or in `scripts/config_template.py`.

| Input | Description | Commit to GitHub? |
|---|---|---:|
| `SNCA_mQTL_candidates_from_word.csv - Hoja 1.csv` | Curated SNCA mQTL candidate variant table | Only if cleared for sharing |
| `chr4_EUR_release11_vwb.pvar` | GP2 Release 11 chromosome 4 imputed variant metadata | No |
| `SNCA_region_EUR_variants_QC.csv` | Regional SNCA variant QC metadata | Approved summary only |
| `SNCA_region_EUR_QC.raw` | Regional genotype dosage matrix | No |
| `SNCA_EUR_MoCA_adjusted_results_with_QC_corrected_merge.csv` | Prior regional MoCA association output | Approved summary only |
| `SNCA_EUR_age_onset_results_with_QC_corrected_merge.csv` | Prior regional age-at-onset association output | Approved summary only |

## Expected outputs

When adapted to this repository layout, approved outputs should be written to `results/tables/` and `results/figures/`.

Main tables:

- `SNCA_mQTL_CpG_summary_from_word.csv`
- `SNCA_mQTL_focused_variants_available_QC.csv`
- `SNCA_mQTL_focused_extract.txt`
- `SNCA_mQTL_focused_case_control_result.csv`
- `SNCA_mQTL_variant_availability_summary.csv`
- `SNCA_mQTL_focused_integrated_PD_result.csv`
- `SNCA_mQTL_focused_MoCA_adjusted_result.csv`
- `SNCA_mQTL_focused_age_onset_result.csv`
- `SNCA_mQTL_focused_final_summary.csv`
- `SNCA_mQTL_focused_final_summary_full.csv`
- `Table1_SNCA_mQTL_results.csv`
- `Supplementary_Table_S1_SNCA_mQTL_candidate_variants_GP2_availability.csv`

Main figure:

- `Figure_SNCA_mQTL_forestplot.png`

## Software

| Software | Version | Use |
|---|---:|---|
| Python | 3.9+ | Data handling, regression modeling, plotting |
| Jupyter Notebook | current | Interactive workflow |
| pandas | 1.5+ | Tables, parsing, merges |
| numpy | 1.23+ | Numerical operations |
| statsmodels | 0.13+ | Logistic regression |
| matplotlib | 3.6+ | Forest plot |
| PLINK 2.0 | current | Optional genotype extraction from GP2 data |

## Reproducibility

Create the conda environment:

```bash
conda env create -f environment.yml
conda activate snca-mqtl-gp2
```

Run the notebook:

```bash
jupyter lab notebooks/01_SNCA_mQTL_candidate_followup.ipynb
```

Optional genotype extraction script:

```bash
bash scripts/run_plink_extract_mqtl.sh
```

## GitHub setup

Suggested repository name:

```text
SNCA-mQTL-followup-GP2
```

Initial upload:

```bash
git init
git add .
git commit -m "Initial GP2 SNCA mQTL follow-up repository"
git branch -M main
git remote add origin https://github.com/GP2code/SNCA-mQTL-followup-GP2.git
git push -u origin main
```

Replace the repository name if GP2code approves a different title.

## Citation

If you use this repository, cite the corresponding manuscript once available. Until publication, cite this code repository and the relevant GP2 data release according to GP2/AMP-PD guidance.

## License

This repository uses the MIT License unless otherwise specified.

## Contact

For questions about the analysis workflow, open an issue in this repository or contact the corresponding analysis team.
