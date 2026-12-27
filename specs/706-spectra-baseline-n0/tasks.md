---
description: "Task list for change 706 — SPECTRA baseline N=0"
---

# Tasks: SPECTRA baseline N=0

**Input**: [plan.md](plan.md), [spec.md](spec.md), [research.md](research.md), [data-model.md](data-model.md), [quickstart.md](quickstart.md)

**Tests**: required by FR-008.

## Phase 1: Setup

- [ ] T001 Commit planning Markdown only in `specs/706-spectra-baseline-n0/` (INV-SDD-001)

## Phase 2: Foundational

- [ ] T002 Clone SPECTRA to `/tmp/spectra-n0`, check out `707be422acd8413bbb2f3f9e58f10238a4a2d145`, confirm a clean tree, and prepare the evaluator at `95adda7760e11d6ed4627effc0677f6c13fd1acd` in a separate worktree (FR-001; data-model.md `target`, `evaluator`)

## Phase 3: User Story 1 — reproduce N=0 (P1)

- [ ] T003 [US1] Run `guido audit` from the pinned evaluator into a temporary folder, copy `audit.json` and `audit.md` unchanged to `baselines/spectra/n0/`, and record their SHA-256 (FR-005; data-model.md `inventory`)
- [ ] T004 [US1] Re-clone the target and rerun T003 into a second folder; confirm both digests match (FR-006, SC-001)

## Phase 4: User Story 2 — claim only what is supported (P1)

- [ ] T005 [US2] Write `baselines/spectra/n0/baseline-n0.json` with data-model.md `target`, `evaluator`, `assessment.scope`, `assessment.rubric`, `assessment.protocol`, `observations.*`, `claim_boundary`, `inventory` and `independence`; each observation names the missing calibration-v0.1 basis (FR-001..FR-005, SC-002)
- [ ] T006 [US2] Write `baselines/spectra/n0/baseline-n0.md` from the JSON: revisions, scope, six statuses, limitations, inventory digests, presence-only label (FR-007)
- [ ] T007 Commit T003–T006 as data only

## Phase 5: User Story 3 — refuse incompatible comparisons (P2)

- [ ] T008 [US3] Add `tests/test_spectra_baseline_n0.py`: baseline loads; six dimensions are NOT_ASSESSED ×5 and NOT_TESTED ×1 with limitations; Markdown statuses match the JSON; inventory digests match the stored files; self-compare gives 0 changes; five variants (data-model.md negative controls) are rejected naming the field (FR-008, SC-003)

## Phase 6: Polish

- [ ] T009 Write `specs/706-spectra-baseline-n0/evidence.md` and a CHANGELOG entry; confirm `git diff --stat main -- src/` is empty (FR-009, SC-004)
- [ ] T010 Run the suite, verifier and change checker; push; open a draft PR; confirm both checks on the exact head (SC-004)

## Dependencies

T001 → T002 → T003 → T004 → T005 → T006 → T007 → T008 → T009 → T010.

## Implementation strategy

US1 and US2 are N=0 itself; US3 proves it is safe to compare against.
