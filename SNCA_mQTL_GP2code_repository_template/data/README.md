# Data directory

This directory documents the expected data structure. Controlled-access data should not be committed.

```text
data/
├── raw/         # GP2 release files and genotype inputs; not committed
├── interim/     # temporary working files; not committed
├── processed/   # approved derived summary tables only
└── external/    # public or manuscript-curated candidate files, if cleared
```

The main notebook currently references GP2 environment paths such as `/home/jupyter/...`. For repository use, adapt those paths through `scripts/config_template.py` or edit the notebook path variables directly.
