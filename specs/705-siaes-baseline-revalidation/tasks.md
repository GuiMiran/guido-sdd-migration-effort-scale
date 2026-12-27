---
description: "Task list for change 705 — SIAES baseline revalidation"
---

# Tasks: SIAES baseline revalidation (705)

**Input**: [plan.md](plan.md), [spec.md](spec.md), [research.md](research.md), [data-model.md](data-model.md)

**Tests**: required (FR-009: each defect fails first).

## Phase 1: Setup

- [x] T001 Commit planning Markdown only in `specs/705-siaes-baseline-revalidation/` (INV-SDD-001)

## Phase 2: Foundational

- [x] T002 Add a `valid()` helper in `tests/test_baseline.py` that returns the existing `sample()` with `claim_boundary` and repository identities, reused by all new tests (no change to `sample()`)

## Phase 3: User Story 1 — no comparison across systems (P1)

**Independent test**: compare refuses a different target or evaluator repository.

- [x] T003 [P] [US1] Test `test_d1_compare_rejects_other_target_repository` in `tests/test_baseline.py` (FR-001; data-model.md Comparison compatibility `target.repository`)
- [x] T004 [P] [US1] Test `test_d4_compare_rejects_other_evaluator_repository` in `tests/test_baseline.py` (FR-002; data-model.md Comparison compatibility `evaluator.repository`)

## Phase 4: User Story 2 — no hidden grade or unsupported claim (P1)

**Independent test**: each defective baseline is refused; the valid sample still round-trips.

- [x] T005 [P] [US2] Test `test_d2_rejects_nested_grade_keys` (score in an observation, `Level` in assessment, `confidence_percentage` in target) in `tests/test_baseline.py` (FR-003; data-model.md Baseline grade keys)
- [x] T006 [P] [US2] Test `test_d3_requires_repository_identities` (missing and malformed) in `tests/test_baseline.py` (FR-004; data-model.md `Baseline.target.repository`, `Baseline.evaluator.repository`)
- [x] T007 [P] [US2] Test `test_d5_observed_requires_evidence`, also asserting NOT_TESTED with empty evidence stays valid, in `tests/test_baseline.py` (FR-005; data-model.md `Observation.evidence`)
- [x] T008 [P] [US2] Test `test_d6_limitations_must_be_text_list` in `tests/test_baseline.py` (FR-006; data-model.md `Observation.limitations`, `Observation.evidence`)
- [x] T009 [P] [US2] Test `test_d7_requires_claim_boundary` (missing and empty) in `tests/test_baseline.py` (FR-007; data-model.md `Baseline.claim_boundary`)
- [x] T010 [US2] Run the suite on the unchanged 702 code and record the 7 failures (RED) in evidence.md; commit the tests alone (FR-009, SC-001)
- [x] T011 [US1] [US2] Fix `validate` and `compare` in `src/guido_auditor/baseline.py` per data-model.md until T003–T009 pass, keeping `siaes-compare/0.1` output for compatible inputs unchanged (FR-001..FR-008, SC-002)

## Phase 5: User Story 3 — honest closure of 702 (P2)

- [x] T012 [US3] Update `docs/siaes-baseline.md` with the enforced rules; do not edit `specs/702-siaes-baseline/*` (FR-010)
- [x] T013 [US3] Write `specs/705-siaes-baseline-revalidation/evidence.md`: 702 requirement review table for all 11 IDs, D1–D7 red/green, reproduced #11 failure, 702 T7 closed by reference, T8 as next change, reviewer PENDING (FR-010, FR-011, SC-003)
- [x] T014 [US3] Add a CHANGELOG.md entry

## Phase 6: Polish

- [x] T015 Run the full suite, the repository verifier and the change checker against `main`; record in evidence.md
- [ ] T016 Push, open a draft PR and confirm both required checks on the exact head (SC-004)

## Dependencies

T001 → T002 → T003–T009 → T010 → T011 → T012–T014 → T015 → T016.

## Parallel opportunities

T003–T009 are independent tests in one file; they can be written together.

## Implementation strategy

US1 and US2 together are the MVP; US3 is documentation and evidence.
