# Research — Change 706

## R1 Status per dimension
- **Decision**: five dimensions NOT_ASSESSED, Reconstructability NOT_TESTED.
- **Rationale**: calibration-v0.1 requires, for any supported observation, a reviewed obligation inventory and two independent reviewers. Neither exists; the evaluating session is not independent of SPECTRA's authorship. Reconstructability needs a frozen isolated trial; none was run for this scope.
- **Alternatives**: marking dimensions OBSERVED from file presence (rejected: calibration says presence is not quality, and an unreviewed observation is unsupported).

## R2 Reproducible inventory
- **Decision**: run `PYTHONPATH=src python -m guido_auditor.cli audit /tmp/spectra-n0 --output-dir <out>` from the evaluator at `95adda77…`, twice, from fresh clones at the same path; compare SHA-256 of `audit.json` and `audit.md`.
- **Rationale**: `audit.json` contains the absolute path and `git rev-parse` commit; a fixed path makes the bytes stable.

## R3 Scope
- **Decision**: `layers/`, `SPECTRA-PROMPT.md`, `docs/ejemplos/{contabilidad,facturacion,proyectos-horas,tesoreria}/specs`, `docs/ejemplos/plataforma-modular`. Excluded: code, tests, website, catalog, `docs/ejemplos/saas-facturacion`, other repositories.
- **Rationale**: the artefacts SPECTRA presents as its specification product. The audit itself still inventories the whole repository; the scope bounds what a later review will assess.
