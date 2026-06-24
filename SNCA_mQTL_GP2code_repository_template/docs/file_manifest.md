# File manifest

## Code and notebooks

| File | Purpose |
|---|---|
| `notebooks/01_SNCA_mQTL_candidate_followup.ipynb` | Main notebook for the mQTL candidate follow-up workflow. |
| `scripts/snca_mqtl_utils.py` | Reusable helper functions for coordinate parsing, pvar loading, INFO-field parsing, and QC filtering. |
| `scripts/config_template.py` | Template paths for adapting the notebook to a GP2 workspace. |
| `scripts/run_plink_extract_mqtl.sh` | Optional PLINK 2 extraction script for the retained mQTL target variant. |

## Documentation

| File | Purpose |
|---|---|
| `README.md` | Repository-level overview. |
| `docs/analysis_overview.md` | Detailed analysis plan and modeling notes. |
| `docs/data_access.md` | Controlled-access data guidance. |
| `docs/repository_tree.md` | Human-readable repository structure. |
| `docs/results_dictionary.md` | Expected output table and figure descriptions. |
| `qc/variant_qc_plan.md` | Variant-level QC plan and inclusion/exclusion criteria. |
| `sops/SOP_data_handling.md` | Data protection and handling SOP. |
| `sops/SOP_reproducible_analysis.md` | Reproducible analysis SOP. |

## Expected input files

| File | Description | GitHub status |
|---|---|---|
| `SNCA_mQTL_candidates_from_word.csv - Hoja 1.csv` | Curated candidate table | Commit only if approved |
| `chr4_EUR_release11_vwb.pvar` | GP2 chromosome 4 imputed variant metadata | Never commit |
| `SNCA_region_EUR_variants_QC.csv` | Regional SNCA variant QC table | Commit only if approved |
| `SNCA_region_EUR_QC.raw` | Regional genotype dosage file | Never commit |
| `SNCA_EUR_MoCA_adjusted_results_with_QC_corrected_merge.csv` | Regional MoCA association output | Commit only if approved |
| `SNCA_EUR_age_onset_results_with_QC_corrected_merge.csv` | Regional age-at-onset association output | Commit only if approved |
