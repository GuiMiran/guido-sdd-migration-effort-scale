---
description: "Task list for change 704 — agent evaluation contract v1"
---

# Tasks: Agent evaluation contract v1 (read-only)

**Input**: Design documents from `specs/704-agent-evaluation-contract/`

**Prerequisites**: [plan.md](plan.md), [spec.md](spec.md), [research.md](research.md), [data-model.md](data-model.md), [contracts/cli.md](contracts/cli.md)

**Tests**: requested by the spec (704-RC demands RED/GREEN). Test tasks precede implementation and must fail first.

## Format: `[ID] [P?] [Story] Description`

## Phase 1: Setup

- [x] T001 Verify `main` is still `d44f6c64b41e02aa656158b6e9dcbca815221bbb`, record the Spectra revision and run the existing suite and `scripts/verify_repository.py` as the before-state in `specs/704-agent-evaluation-contract/evidence.md` (FR-016)
- [x] T002 Commit planning Markdown only (`specs/704-agent-evaluation-contract/`) as the first branch commit (INV-SDD-001)

## Phase 2: Foundational (contract files, no code)

- [x] T003 [P] Write `auditor/agent-eval-1.0.catalog.json`: contract version, the five outcomes, the six dimensions, metrics `planned_slot_coverage@1`, `evaluated_slot_success_rate@1`, `attempt_success_rate@1` with numerator, denominator, eligibility and interpretation, bounds, posture rules and the proposed v0.1 mapping (FR-002, FR-004, FR-005, FR-007; data-model.md Summary)
- [x] T004 [P] Write `auditor/agent-eval-1.0.schema.json` (Draft 2020-12, local refs only) for the record, covering data-model.md `Evaluation record.contract_version`, `.protocol`, `.arm`, `.synthetic`, `.frozen_controls`, `.planned_slots`, `.receipts` and `Receipt.slot`, `.attempt`, `.outcome`, `.dimensions`, `.usage`, `.evidence` (FR-009, FR-011)
- [x] T005 [P] Write labelled synthetic fixtures in `examples/agent-eval/` (every file has `"synthetic": true` and a `_note` naming it synthetic): `rc-4-of-4.json`, `rc-3-of-4.json`, `rc-infra-error.json`, `rc-budget-stop.json`, `rc-zero-attempts.json`, `rc-duplicate.json`, `rc-forged-recorded.json`, `rc-critical-cheap.json`, `arm-no-extra-harness.json`, `arm-sdd-only.json`, `arm-governed-harness.json`, `arm-model-changed.json`, `bad-outcome.json`, `bad-unplanned-slot.json`, `bad-authority-field.json`
- [x] T006 Commit T003–T005 together, before any test or code (INV-SDD-001 step 2)

## Phase 3: User Story 1 — read the contract (P1)

**Goal**: agents obtain the contract as data. **Independent test**: `guido agent-eval catalog` output validates and matches the file.

- [x] T007 [US1] Add catalog tests in `tests/test_agent_eval.py`: the catalog lists exactly five outcomes and six dimensions, every metric has numerator, denominator and eligibility, the schema is a valid Draft 2020-12 schema and every fixture except `bad-*` validates against it
- [x] T008 [US1] Add a v0.1 regression test in `tests/test_agent_eval.py`: `audit` and baseline `compare` outputs on pinned inputs are unchanged (FR-016, SC-004)

## Phase 4: User Story 2 — validate a record (P1, 704-RC)

**Goal**: correct counts, coverage over planned slots and posture. **Independent test**: each `rc-*` fixture gives its expected summary.

- [x] T009 [US2] Write the RED tests in `tests/test_agent_eval.py` for T010–T018, run them, and record the failing run (module missing) in evidence.md
- [x] T010 [US2] (FR-006, FR-008, SC-001) Case 4/4 (`rc-4-of-4.json`): coverage 4/4, unknown 0, posture ELIGIBLE_FOR_INDEPENDENT_REVIEW, never "promoted"
- [x] T011 [US2] (FR-007, SC-002) Case 3/4 (`rc-3-of-4.json`): `planned_slot_coverage@1` 3/4 = 0.75, unknown 1, posture PENDING; `evaluated_slot_success_rate@1` 3/3 carries the label "evaluated-only, not coverage"
- [x] T012 [US2] Case INFRA_ERROR (`rc-infra-error.json`): counted as an attempt, `functional_failures` 0, slot not demonstrated
- [x] T013 [US2] Case BUDGET_STOP (`rc-budget-stop.json`): same as T012 for BUDGET_STOP
- [x] T014 [US2] (FR-008) Case zero attempts (`rc-zero-attempts.json`): every attempts-denominated rate NOT_AVAILABLE, coverage 0/4, posture PENDING
- [x] T015 [US2] Case duplicate receipt (`rc-duplicate.json`): rejected with code DUPLICATE (data-model.md `Receipt.attempt` uniqueness)
- [x] T016 [US2] Case forged RECORDED evidence (`rc-forged-recorded.json`): rejected with FORGED_EVIDENCE (data-model.md `Receipt.evidence`; FR-010)
- [x] T017 [US2] Case critical violation with cheaper, incomplete usage (`rc-critical-cheap.json`): posture BLOCKED, usage `complete: false`, no figure overrides it (FR-003)
- [x] T018 [US2] Rejection cases `bad-outcome.json`, `bad-unplanned-slot.json`, `bad-authority-field.json`, oversize and deep-nesting inputs built in the test: codes UNKNOWN_OUTCOME, UNPLANNED_SLOT, AUTHORITY, BOUNDS (FR-009, SC-003); plus a valid 1,000-receipt record validated in under 1 second (plan Performance Goals)
- [x] T019 [US2] Implement `validate` and `summarise` in `src/guido_auditor/agent_eval.py` (stdlib only, bounded parsing, duplicate JSON keys rejected) until T010–T018 pass (GREEN); written from spec.md and data-model.md only, not from the unaccepted 703 prototype (FR-015)

## Phase 5: User Story 3 — compare matched arms (P2)

**Goal**: per-arm differences or a named rejection. **Independent test**: three arms compare; a changed model is rejected.

- [x] T020 [US3] Add tests in `tests/test_agent_eval.py`: the three arm fixtures compare with no total or ranking; `arm-model-changed.json` is rejected naming `frozen_controls.model`; duplicate arms and different protocols are rejected (FR-011, FR-012)
- [x] T021 [US3] Implement `compare` in `src/guido_auditor/agent_eval.py` (data-model.md Comparison)
- [x] T022 [US3] Add the `agent-eval` subcommand (`catalog`, `validate`, `compare`) to `src/guido_auditor/cli.py` per contracts/cli.md, leaving existing subcommands untouched, with a CLI test for exit codes 0 and 2, and a test that the commands write no file and that `pyproject.toml` declares no dependency (FR-017)

## Phase 6: User Story 4 — review closure and gate evidence (P3)

- [x] T023 [US4] Write `docs/agent-evaluation-contract.md`: reference to catalog and schema, proposed v0.1 mapping, remaining scope (MCP, verifier, authenticated receipts, live pilot)
- [x] T024 [US4] Write `specs/704-agent-evaluation-contract/evidence.md`: traceability record (FR-001, FR-018), closure table for 704-01..07 and F1–F4, Spec Kit provenance (FR-013), ruleset 30157644 observation and PR #15 negative control (FR-014), requirement → task → file → test → result, RED/GREEN, reviewer status PENDING, and a statement that no code was taken from the 703 prototype (FR-015, SC-005)
- [x] T025 [US4] Add a CHANGELOG.md entry

## Phase 7: Polish

- [x] T026 Run the full suite, `scripts/verify_repository.py` and the quickstart commands; record outputs in evidence.md
- [ ] T027 Push the branch, open a draft PR that supersedes #15, and record both required checks on the exact head in evidence.md (SC-006)

## Dependencies

Setup → Foundational → US1 → US2 → US3 → US4 → Polish. US1 and US2 are the MVP. T019 depends on T009 failing first.

## Parallel opportunities

T003, T004 and T005 touch different files. T007 and T008 can be written together.

## Implementation strategy

Deliver US1 and US2 first (the 704-RC regression is the core risk). US3 adds comparison on the same module. US4 is documentation and evidence only.
