#!/usr/bin/env bash
set -euo pipefail

# Optional PLINK 2 extraction template for the retained SNCA mQTL target variant.
# Edit these paths inside the approved GP2 analysis environment.

PGEN_PREFIX="/home/jupyter/workspace/gp2_tier2_eu_release11/imputed_genotypes/EUR/chr4_EUR_release11_vwb"
EXTRACT_FILE="results/tables/SNCA_mQTL_focused_extract.txt"
OUT_PREFIX="results/tables/SNCA_mQTL_focused_EUR"

plink2 \
  --pfile "${PGEN_PREFIX}" \
  --extract "${EXTRACT_FILE}" \
  --export A \
  --out "${OUT_PREFIX}"
