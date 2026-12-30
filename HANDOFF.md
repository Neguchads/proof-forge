# Handoff

**Date:** 2026-12-30
**Repository:** `Neguchads/proof-forge`
**Permanent branches:** `main`, `development`

## Confirmed

- The public package contains the complete skill and 18 internal skills.
- 93 of 95 package files match the source byte-for-byte by SHA-256. Two references were adapted only to remove machine-specific paths: `skills/using-superpowers/references/manus-tools.md` and `skills/proof-records/references/workspace-governance.md`.
- `pf-lint` passes; `pf-benchmark` reports 65/65 structural wording points, not behavioral compliance.
- The release notes and MIT attribution are included. No machine-specific absolute paths or secret-pattern matches remain.

## Next step

For future changes, work on `development`, rerun the package validators and public-content scan, then open a pull request to `main`. Keep `release/` notes and Git tags aligned with each version.