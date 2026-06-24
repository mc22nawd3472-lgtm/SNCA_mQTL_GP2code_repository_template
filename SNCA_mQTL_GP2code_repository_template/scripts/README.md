# Scripts

| Script | Purpose |
|---|---|
| `config_template.py` | Centralized path template for adapting the notebook to a GP2 workspace. |
| `snca_mqtl_utils.py` | Helper functions for coordinate parsing, pvar loading, INFO-field parsing, and QC filtering. |
| `run_plink_extract_mqtl.sh` | Optional PLINK 2 script for extracting the retained mQTL target variant. |

Copy `config_template.py` to `config.py` for local use. The `.gitignore` file excludes `config.py` to avoid committing local paths.
