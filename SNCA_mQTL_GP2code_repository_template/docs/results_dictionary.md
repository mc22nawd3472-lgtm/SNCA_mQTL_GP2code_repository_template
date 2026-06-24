# Results dictionary

## Tables

| Output | Description |
|---|---|
| `SNCA_mQTL_CpG_summary_from_word.csv` | CpG-level summary of candidate mQTL variants, including number of linked variants and strongest mQTL evidence. |
| `SNCA_mQTL_focused_variants_available_QC.csv` | Candidate variants present in GP2 imputed metadata and passing MAF/R² filters. |
| `SNCA_mQTL_focused_extract.txt` | Variant IDs selected for focused genotype extraction. |
| `SNCA_mQTL_focused_case_control_result.csv` | Logistic regression result for PD case-control status and the retained target variant. |
| `SNCA_mQTL_variant_availability_summary.csv` | Counts of candidate variants found in GP2 metadata and retained after QC. |
| `SNCA_mQTL_focused_integrated_PD_result.csv` | PD association result merged with mQTL and GP2 QC metadata. |
| `SNCA_mQTL_focused_MoCA_adjusted_result.csv` | Target-variant MoCA association row extracted from regional SNCA results. |
| `SNCA_mQTL_focused_age_onset_result.csv` | Target-variant age-at-onset association row extracted from regional SNCA results. |
| `SNCA_mQTL_focused_final_summary.csv` | Compact summary of mQTL and PD association evidence. |
| `SNCA_mQTL_focused_final_summary_full.csv` | Expanded summary including PD, MoCA, and age-at-onset results. |
| `Table1_SNCA_mQTL_results.csv` | Manuscript-style table of clinical association results. |
| `Supplementary_Table_S1_SNCA_mQTL_candidate_variants_GP2_availability.csv` | Candidate-level availability and QC status table. |

## Figures

| Output | Description |
|---|---|
| `Figure_SNCA_mQTL_forestplot.png` | Forest plot summarizing PD risk, MoCA, and age-at-onset estimates for the retained target variant. |

## Key variables

| Variable | Meaning |
|---|---|
| `rsID` | dbSNP rs identifier. |
| `GP2_variant_ID` | GP2-formatted variant identifier. |
| `linked_CpG_site` | CpG site linked to the candidate mQTL variant. |
| `reported_mQTL_beta` | Candidate-source mQTL effect estimate. |
| `reported_mQTL_p_value` | Candidate-source mQTL p-value. |
| `GP2_MAF` | Minor allele frequency from GP2 imputed metadata. |
| `GP2_imputation_R2` | Imputation quality metric from GP2 metadata. |
| `GP2_imputed_status` | Candidate availability and QC status in GP2. |
| `exclusion_or_retention_reason` | Human-readable reason for exclusion or retention. |
