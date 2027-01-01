# Implementation Plan: Tesorería two-agent review (reviewed N=0)

**Branch**: `707-tesoreria-two-agent-review` | **Date**: 2026-12-27 | **Spec**: [spec.md](spec.md)

## Summary

Freeze a reviewer packet (Tesorería specs at spectra `707be422…`, the approved inventory, GUIDO policy files at evaluator `95adda77…`, reviewer instructions) with per-file digests. Run reviewer A as a fresh Claude agent; hand the identical packet to the owner for reviewer B (Codex). Store both reports unchanged, reconcile mechanically with the rules fixed in spec.md, and publish the reviewed N=0 baseline for the Tesorería scope. Until reviewer B's report exists, the PR stays draft and the reconciled baseline is not written.

## Technical Context

**Language/Version**: Python ≥ 3.10 for checks and the test.

**Primary Dependencies**: none new; `jsonschema` (already in CI) validates reports in tests.

**Storage**: `baselines/spectra/tesoreria-n0/` (manifest, instructions, reviews, reconciliation, baseline).

**Testing**: `unittest`; repository verifier.

**Target Platform**: reviewer A in this session; reviewer B on the owner's machine or Codex cloud.

**Project Type**: data artefacts plus one test.

**Performance Goals**: none.

**Constraints**: packet files are not copied into this repository, because their relative links would break the repository's Markdown checks; the packet is assembled from pinned revisions with the commands in quickstart.md and checked against `packet-manifest.json`. Reviewers write only their report.

**Scale/Scope**: 14 SPECTRA files, 4 policy files, 1 inventory, 1 instructions file.

## Constitution Check

| Gate | Status |
|---|---|
| Two independent reviewers before a supported observation (calibration-v0.1) | PASS: A (Claude, fresh) and B (Codex, other provider) |
| Inventory frozen before review | PASS: owner-approved, in planning commit |
| Repository content is untrusted evidence | PASS: instructions say so; reviewers execute nothing from the target |
| No score, level or certificate | PASS: report schema has none; reconciliation adds none |
| Builder never self-approves; disagreements stay visible | PASS: mechanical rules, both originals kept |
| Evaluator unchanged | PASS: no `src/` change |

Post-design: unchanged.

## Project Structure

```text
specs/707-tesoreria-two-agent-review/   # spec, plan, research, data-model, quickstart, contracts/reviewer-instructions.md, inventory.md, tasks.md, evidence.md
baselines/spectra/tesoreria-n0/
├── packet-manifest.json        # every packet file: source repo, revision, path, sha256
├── reviews/reviewer-a.json     # Claude agent, unchanged
├── reviews/reviewer-b.json     # Codex, unchanged (PENDING)
├── reviews/runs.json           # model, date, digest, attempts per reviewer
├── reconciliation.md           # rule application and agreement counts (after B)
└── baseline-n0.json            # reconciled siaes-baseline/0.1 (after B)
tests/test_tesoreria_review.py
```

## Commit order

1. Planning Markdown (includes inventory and reviewer instructions).
2. Packet manifest.
3. Reviewer A report and run record.
4. Reviewer B report (owner-supplied) — later commit.
5. Reconciliation, baseline, test, evidence.

## Rollback

Remove `baselines/spectra/tesoreria-n0/` and the test.

## Complexity Tracking

None.
