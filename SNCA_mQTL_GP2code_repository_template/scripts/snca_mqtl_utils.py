"""Utility functions for SNCA mQTL candidate follow-up analyses."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable

import numpy as np
import pandas as pd


def extract_chr4_position(value: object) -> float:
    """Extract the first chr4 base-pair position from a string.

    Examples
    --------
    >>> extract_chr4_position("chr4:89713170")
    89713170
    >>> extract_chr4_position("chr4:89724236..89724236")
    89724236
    """
    if pd.isna(value):
        return np.nan
    match = re.search(r"chr4:(\d+)", str(value))
    if match:
        return int(match.group(1))
    return np.nan


def extract_info_value(info: object, key: str) -> float | str | None:
    """Extract a key-value pair from a pvar INFO field."""
    if pd.isna(info):
        return np.nan
    match = re.search(rf"{re.escape(key)}=([^;]+)", str(info))
    if not match:
        return np.nan
    value = match.group(1)
    try:
        return float(value)
    except ValueError:
        return value


def load_pvar(pvar_path: str | Path) -> pd.DataFrame:
    """Load a GP2 pvar file without retaining comment lines."""
    pvar_path = Path(pvar_path)
    pvar = pd.read_csv(pvar_path, sep="\t", comment="#", header=None)

    if pvar.shape[1] == 7:
        pvar.columns = ["CHROM", "POS", "ID", "REF", "ALT", "FILTER", "INFO"]
    elif pvar.shape[1] >= 8:
        pvar = pvar.iloc[:, :8]
        pvar.columns = ["CHROM", "POS", "ID", "REF", "ALT", "QUAL", "FILTER", "INFO"]
    else:
        raise ValueError(f"Unexpected pvar column count: {pvar.shape[1]}")

    pvar["POS"] = pd.to_numeric(pvar["POS"], errors="coerce")
    if "INFO" in pvar.columns:
        pvar["MAF"] = pvar["INFO"].apply(lambda x: extract_info_value(x, "MAF"))
        pvar["R2"] = pvar["INFO"].apply(lambda x: extract_info_value(x, "R2"))
        pvar["AF"] = pvar["INFO"].apply(lambda x: extract_info_value(x, "AF"))
    return pvar


def prepare_candidate_table(candidate_file: str | Path) -> pd.DataFrame:
    """Load and format the SNCA mQTL candidate table."""
    candidates = pd.read_csv(candidate_file)
    candidates["cpg_position"] = candidates["cpg_pos"].apply(extract_chr4_position)
    candidates["variant_position"] = candidates["region_seq"].apply(extract_chr4_position)
    candidates["p_mqtl"] = pd.to_numeric(candidates["p_mqtl"], errors="coerce")
    candidates["beta_mqtl"] = pd.to_numeric(candidates["beta_mqtl"], errors="coerce")
    return candidates


def match_candidates_to_pvar(candidates: pd.DataFrame, pvar: pd.DataFrame) -> pd.DataFrame:
    """Match candidate variants to pvar metadata by genomic position."""
    left = candidates.copy()
    right = pvar.copy()
    left["variant_position"] = pd.to_numeric(left["variant_position"], errors="coerce")
    right["POS"] = pd.to_numeric(right["POS"], errors="coerce")
    return left.merge(right, left_on="variant_position", right_on="POS", how="inner")


def filter_variant_qc(df: pd.DataFrame, min_maf: float = 0.01, min_r2: float = 0.80) -> pd.DataFrame:
    """Retain variants satisfying MAF and imputation R² thresholds."""
    out = df.copy()
    out["MAF"] = pd.to_numeric(out["MAF"], errors="coerce")
    out["R2"] = pd.to_numeric(out["R2"], errors="coerce")
    return out[(out["MAF"] >= min_maf) & (out["R2"] >= min_r2)].copy()


def find_columns_containing(columns: Iterable[str], token: str) -> list[str]:
    """Return column names containing a target token."""
    return [column for column in columns if token in str(column)]
