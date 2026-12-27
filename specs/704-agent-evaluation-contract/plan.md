# Implementation Plan: Agent evaluation contract v1 (read-only)

**Branch**: `704-agent-evaluation-contract` | **Date**: 2026-12-27 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `specs/704-agent-evaluation-contract/spec.md`

## Summary

Publish `guido-agent-eval/1.0`: a JSON Schema, a metric catalog and a pure, stdlib-only validator and comparator, exposed as a read-only `guido agent-eval` subcommand. The validator computes planned-slot coverage over all planned slots (704-RC), keeps the five outcomes apart, applies a non-compensating posture over six required dimensions, and rejects malformed, duplicate, forged or non-comparable records. Labelled synthetic fixtures cover the three pilot arms and every regression case. v0.1 code paths are untouched.

## Technical Context

**Language/Version**: Python ≥ 3.10 (`pyproject.toml`); CI runs 3.10.

**Primary Dependencies**: standard library only at runtime. `jsonschema==4.23.0` is already pinned in `requirements-ci.txt` and is used only by tests and `scripts/verify_repository.py`. No new dependency.

**Storage**: none. Contract, catalog and fixtures are versioned JSON files in the repository; commands read the files they are given and write nothing.

**Testing**: `unittest` (`PYTHONPATH=src python -m unittest discover -s tests -v`) and `python scripts/verify_repository.py`.

**Target Platform**: any OS with Python; CI on `ubuntu-latest` (GUIDO verification) and `ubuntu-24.04` (INV-SDD-001).

**Project Type**: library with CLI (`guido` entry point).

**Performance Goals**: validating the largest permitted record (1,000 receipts) completes in under 1 second on CI hardware.

**Constraints**: input bounded to 1 MiB, 1,000 receipts, nesting depth 8; duplicate JSON keys and NaN/Infinity rejected; no network, no subprocess, no model call, no writes; deterministic, sorted output.

**Scale/Scope**: one contract version, about 10 catalog metrics, about 15 fixtures, one new module, one new test file, one new CLI subcommand.

## Constitution Check

`.specify/memory/constitution.md` is the unfilled Spec Kit template, so the gates come from the repository's governing documents.

| Gate | Source | Status |
|---|---|---|
| Read-only; no execution authority | AGENTS.md | PASS: commands read and print only |
| No level or grade from evidence counts | AGENTS.md, SCALE.md | PASS: no score, level or weighted total; authority fields are rejected |
| Missing evidence and invalid runs are not behavioural failures | AGENTS.md | PASS: FR-004, FR-006, FR-008 |
| v0.1 behaviour preserved | 702, calibration-v0.1 | PASS: v0.1 modules not edited; regression test pins outputs |
| INV-SDD-001 ordering | docs/sdd-change-policy.md | PASS: commit 1 = planning Markdown only; commit 2 = contract, catalog and fixtures; then tests (RED), then code (GREEN) |
| No gate weakening | docs/sdd-change-policy.md | PASS: `.github/` untouched; ruleset not modified |
| Never self-approve | harness command | PASS: reviewer status PENDING in evidence.md |

Re-check after Phase 1 design: unchanged, all PASS.

## Project Structure

### Documentation (this feature)

```text
specs/704-agent-evaluation-contract/
├── spec.md
├── plan.md               # this file
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/cli.md
├── checklists/requirements.md
├── tasks.md              # /speckit-tasks
└── evidence.md           # added after implementation
```

### Source Code (repository root)

```text
auditor/
├── agent-eval-1.0.schema.json     # new: record schema (Draft 2020-12)
└── agent-eval-1.0.catalog.json    # new: outcomes, dimensions, metrics, bounds, proposed v0.1 mapping
examples/agent-eval/                # new: labelled synthetic fixtures only
src/guido_auditor/
├── agent_eval.py                   # new: pure validate / summarise / compare
└── cli.py                          # edited: adds the agent-eval subcommand only
tests/
└── test_agent_eval.py              # new
docs/agent-evaluation-contract.md   # new: human reference, links catalog
CHANGELOG.md                        # edited
```

**Structure Decision**: extend the existing single package. Keeping the contract files next to `auditor/report-schema.json` lets the existing verifier discover them; the existing v0.1 modules (`baseline.py`, `profile.py`, the audit path of `cli.py`) are not edited.

## Commit order (INV-SDD-001)

1. Planning Markdown only: this directory.
2. Contract, catalog and synthetic fixtures (no code).
3. Tests for every 704-RC case: they fail (RED) because the module does not exist; the failing run is recorded.
4. Implementation and CLI subcommand (GREEN).
5. Docs, CHANGELOG and evidence.md.

## Rollback

All new files are additive. Reverting the branch's commits removes the subcommand and contract without touching v0.1 data or history. No migration, no release, no published package.

## Complexity Tracking

No violations to justify.
