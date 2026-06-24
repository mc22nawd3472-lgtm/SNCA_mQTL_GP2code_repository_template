# SOP: Data handling

## Purpose

Define minimum data-protection procedures for the SNCA mQTL candidate follow-up repository.

## Scope

This SOP applies to GP2 genotype data, clinical data, derived dosage files, intermediate tables, and approved summary outputs.

## Rules

1. Do not commit controlled-access data to GitHub.
2. Do not display participant-level records in committed notebook outputs.
3. Clear notebook outputs before committing.
4. Keep local paths and credentials outside version control.
5. Commit only aggregate outputs that have been reviewed and approved for public release.
6. Store temporary files in `data/interim/` or an approved secure workspace.
7. Remove intermediate files that are no longer needed.

## Review before public release

Before sharing results publicly, verify that files contain only aggregate data and cannot identify individual participants directly or indirectly.
