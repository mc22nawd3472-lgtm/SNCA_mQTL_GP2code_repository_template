"""Configuration template for the SNCA mQTL GP2 Release 11 workflow.

Copy this file to `config.py` and edit paths inside the approved GP2 analysis
environment. Do not commit `config.py` if it contains local controlled-access
paths.
"""

from pathlib import Path

# Repository root
REPO_ROOT = Path(__file__).resolve().parents[1]

# Local repository directories
DATA_DIR = REPO_ROOT / "data"
RESULTS_DIR = REPO_ROOT / "results"
TABLES_DIR = RESULTS_DIR / "tables"
FIGURES_DIR = RESULTS_DIR / "figures"

# GP2 Release 11 paths. Edit inside the approved environment.
GP2_RELEASE_DIR = Path("/home/jupyter/workspace/gp2_tier2_eu_release11")
CHR4_PVAR = GP2_RELEASE_DIR / "imputed_genotypes" / "EUR" / "chr4_EUR_release11_vwb.pvar"

# Analysis inputs. Edit as needed.
CANDIDATE_MQTL_TABLE = DATA_DIR / "external" / "SNCA_mQTL_candidates_from_word.csv"
SNCA_REGION_QC_TABLE = DATA_DIR / "processed" / "SNCA_region_EUR_variants_QC.csv"
SNCA_REGION_RAW = DATA_DIR / "raw" / "SNCA_region_EUR_QC.raw"
MOCA_RESULTS = DATA_DIR / "processed" / "SNCA_EUR_MoCA_adjusted_results_with_QC_corrected_merge.csv"
AGE_ONSET_RESULTS = DATA_DIR / "processed" / "SNCA_EUR_age_onset_results_with_QC_corrected_merge.csv"

# Target variant
TARGET_RSID = "rs1246632"
TARGET_GP2_ID = "chr4:89822166:T:TC"
TARGET_DOSAGE_COLUMN = "chr4:89822166:T:TC_T"
TARGET_CPG = "chr4:89828080"

# QC thresholds
MIN_MAF = 0.01
MIN_IMPUTATION_R2 = 0.80
