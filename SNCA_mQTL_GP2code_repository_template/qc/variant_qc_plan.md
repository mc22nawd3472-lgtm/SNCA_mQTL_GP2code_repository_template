# Variant QC plan

## Objective

Evaluate whether curated SNCA mQTL candidate variants are available and analytically usable in GP2 Release 11 European-ancestry imputed genotype data.

## Candidate source

The initial candidate table is expected to contain:

- gene symbol;
- rsID;
- CpG coordinate;
- candidate variant coordinate;
- mQTL beta;
- mQTL p-value.

## Coordinate parsing

Coordinates are parsed from fields containing strings such as:

```text
chr4:89713170
chr4:89724236..89724236
```

The parsed position is merged against GP2 chromosome 4 pvar metadata by base-pair position.

## Inclusion criteria

A candidate variant is retained for downstream follow-up when:

1. it is present in the full GP2 chromosome 4 imputed metadata;
2. it has MAF ≥ 0.01;
3. it has imputation R² ≥ 0.80;
4. it can be identified in the regional genotype dosage file.

## Main retained variant

The retained target variant in the current workflow is:

```text
rs1246632 / chr4:89822166:T:TC_T
```

linked to CpG site:

```text
chr4:89828080
```

## Exclusion labels

Supplementary Table S1 uses the following status labels:

- `Absent from GP2 imputed genotype resource`
- `Present in GP2 imputed genotype resource`
- `Present; failed QC`
- `Present; passed QC`

Exclusion or retention reasons should be explicit and reproducible.
