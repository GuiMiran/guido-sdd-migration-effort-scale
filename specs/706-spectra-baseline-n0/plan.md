# Implementation Plan: SPECTRA baseline N=0

**Branch**: `706-spectra-baseline-n0` | **Date**: 2026-12-27 | **Spec**: [spec.md](spec.md)

## Summary

Data-only change. Capture the `guido audit` inventory of SPECTRA at `707be422…` with the evaluator at `95adda77…`, record its digest, write `baseline-n0.json` (`siaes-baseline/0.1`) and a Markdown summary, and add a test that loads the baseline, self-compares it and rejects five incompatible variants. No `src/` change.

## Technical Context

**Language/Version**: Python ≥ 3.10 (evaluator); CI 3.10.

**Primary Dependencies**: none new.

**Storage**: files under `baselines/spectra/n0/`.

**Testing**: `unittest`; repository verifier.

**Target Platform**: any; inventory captured on Linux.

**Project Type**: data artefact plus one test.

**Performance Goals**: not applicable.

**Constraints**: target inspected read-only at a fixed path `/tmp/spectra-n0`, so the inventory (which records its path) is byte-reproducible; no target code executed.

**Scale/Scope**: 4 data files, 1 test file.

## Constitution Check

Constitution is the unfilled template; gates from AGENTS.md, SCALE.md, calibration-v0.1.

| Gate | Status |
|---|---|
| Never run target code or reserved oracles | PASS: only `git clone` and `guido audit` (file inventory) |
| Missing evidence is not failure; no grade from file counts | PASS: NOT_ASSESSED / NOT_TESTED with reasons; inventory labelled presence-only |
| Supported observation needs reviewed inventory and two independent reviewers | PASS: neither exists, so none is claimed |
| Evaluator unchanged during the cycle | PASS: no `src/` edit (FR-009) |
| INV-SDD-001 order | PASS: planning → data → test → evidence |
| Never self-approve | PASS |

Post-design: unchanged.

## Project Structure

```text
baselines/spectra/n0/
├── baseline-n0.json     # siaes-baseline/0.1
├── baseline-n0.md       # human summary, checked against the JSON by test
├── audit.json           # guido audit output, unchanged
└── audit.md             # guido audit output, unchanged
tests/test_spectra_baseline_n0.py
specs/706-spectra-baseline-n0/evidence.md
```

**Structure Decision**: a top-level `baselines/<target>/<generation>/` folder keeps N=0 separate from fixtures (`examples/`) and from the methodology; N=1 will sit beside it.

## Commit order

1. Planning Markdown. 2. Baseline data files. 3. Test. 4. Evidence and CHANGELOG.

## Rollback

Delete `baselines/spectra/n0/` and the test. Nothing depends on them yet.

## Complexity Tracking

None.
