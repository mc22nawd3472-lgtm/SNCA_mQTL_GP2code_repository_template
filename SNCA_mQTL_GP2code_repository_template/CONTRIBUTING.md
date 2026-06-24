# Contributing

Contributions should improve reproducibility, clarity, documentation, or code quality without exposing controlled-access data.

## Recommended workflow

1. Create a new branch from `main`.
2. Make the smallest coherent change possible.
3. Do not commit raw genotype, phenotype, or participant-level files.
4. Clear notebook outputs before committing.
5. Update documentation when paths, outputs, or assumptions change.
6. Open a pull request with a concise description of the change.

## Commit hygiene

Use clear commit messages, for example:

```bash
git commit -m "Add mQTL variant QC documentation"
git commit -m "Update SNCA mQTL results dictionary"
```

## Data restrictions

Do not commit:

- PLINK binary files;
- raw GP2 release files;
- individual-level dosage matrices;
- clinical datasets with participant identifiers;
- local credentials or access tokens;
- any file not cleared for public release.

## Notebook review checklist

Before a notebook is merged:

- outputs are cleared;
- absolute local paths are documented or moved into a configuration file;
- random seeds are set when applicable;
- expected inputs and outputs are listed;
- no participant-level data are displayed in committed outputs.
