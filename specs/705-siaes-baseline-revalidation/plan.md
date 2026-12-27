# Implementation Plan: SIAES baseline revalidation (705)

**Branch**: `705-siaes-baseline-revalidation` | **Date**: 2026-12-27 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `specs/705-siaes-baseline-revalidation/spec.md`

## Summary

Tighten `validate` and `compare` in `src/guido_auditor/baseline.py` so they enforce rules that change 702 already required: same target and evaluator repository for comparison, no nested grade keys, required repository identities, evidence for OBSERVED, list-typed limitations and a non-empty claim boundary. Add one failing regression test per defect first. Record the 702 review and the reproduced INV-SDD-001 failure of #11. No schema version change, no new file in 702's folder.

## Technical Context

**Language/Version**: Python ≥ 3.10; CI on 3.10.

**Primary Dependencies**: standard library; `jsonschema==4.23.0` unchanged in `requirements-ci.txt`.

**Storage**: none.

**Testing**: `unittest`; `scripts/verify_repository.py`.

**Target Platform**: as for 704.

**Project Type**: library with CLI.

**Performance Goals**: not affected (inputs are single small baseline files).

**Constraints**: `siaes-compare/0.1` output for compatible inputs is byte-identical; the 704 v0.1 regression fixture keeps passing.

**Scale/Scope**: one module edited, one test file extended, docs line, evidence.

## Constitution Check

Constitution file is the unfilled template; gates from AGENTS.md and docs/sdd-change-policy.md.

| Gate | Status |
|---|---|
| Fix = reproduction + expected vs observed + failing regression first | PASS: D1–D7 reproduced on `913af1d`; tests committed before the fix |
| Existing work without prior specs discloses history; never backdate | PASS: spec.md "History disclosure"; 702 files untouched |
| Missing evidence is not a failure; no grade | PASS: tightening only removes ways to smuggle grades |
| No gate weakening | PASS: `.github/` untouched |
| Never self-approve | PASS: reviewer PENDING |

Post-design re-check: unchanged.

## Project Structure

```text
specs/705-siaes-baseline-revalidation/
├── spec.md, plan.md, research.md, data-model.md, quickstart.md
├── checklists/requirements.md
├── tasks.md
└── evidence.md          # after implementation
src/guido_auditor/baseline.py   # edited: validate, compare
tests/test_baseline.py          # extended: D1–D7 regressions
docs/siaes-baseline.md          # edited: list the enforced rules
CHANGELOG.md                    # edited
```

No contracts/ folder: the public interface (`guido compare`, schema `siaes-baseline/0.1`) is unchanged; data-model.md lists the rules.

## Commit order

1. Planning Markdown only.
2. Regression tests for D1–D7 (RED on `913af1d` code).
3. Fix (GREEN).
4. Docs, CHANGELOG, evidence.

## Rollback

Revert the fix commit to restore the 702 behaviour; tests document the difference.

## Complexity Tracking

None.
