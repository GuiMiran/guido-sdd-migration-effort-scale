---
description: "Task list for change 707 — Tesorería two-agent review"
---

# Tasks: Tesorería two-agent review (reviewed N=0)

**Input**: [plan.md](plan.md), [spec.md](spec.md), [research.md](research.md), [data-model.md](data-model.md), [contracts/reviewer-instructions.md](contracts/reviewer-instructions.md), [inventory.md](inventory.md)

**Tests**: required by FR-008.

## Phase 1: Setup

- [ ] T001 Commit planning Markdown only in `specs/707-tesoreria-two-agent-review/`, including the approved inventory and reviewer instructions (INV-SDD-001)

## Phase 2: Foundational

- [ ] T002 Assemble the packet at `/tmp/packet-707` with the quickstart commands and write `baselines/spectra/tesoreria-n0/packet-manifest.json` (data-model.md Packet manifest `files[].source`, `.revision`, `.path`, `.sha256`) (FR-001)

## Phase 3: User Story 1 — blind reviews (P1)

- [ ] T003 [US1] Launch reviewer A as a new Claude agent with only the packet path and `INSTRUCTIONS.md`; store its JSON unchanged as `baselines/spectra/tesoreria-n0/reviews/reviewer-a.json`; retry once if invalid (FR-002, FR-003)
- [ ] T004 [US1] Write `baselines/spectra/tesoreria-n0/reviews/runs.json` for reviewer A (data-model.md Run record `reviewer`, `provider`, `model`, `date`, `attempts`, `sha256`, `valid`)
- [ ] T005 [US1] Hand the packet to the owner for reviewer B (Codex); on receipt store `reviews/reviewer-b.json` unchanged and add its run record (FR-002, FR-003). Blocks T006–T009.

## Phase 4: User Story 2 — mechanical reconciliation (P1)

- [ ] T006 [US2] Write `baselines/spectra/tesoreria-n0/reconciliation.md` applying data-model.md Reconciliation rules and agreement counts (FR-004, FR-005, SC-003)
- [ ] T007 [US2] Write `baselines/spectra/tesoreria-n0/baseline-n0.json` (data-model.md Reviewed baseline: scope, rubric, protocol, observations, `independence`, `reviews`) (FR-006, FR-007)

## Phase 5: User Story 3 — repeatable (P2)

- [ ] T008 [US3] Add `tests/test_tesoreria_review.py`: both reports validate; stored digests match; recomputing the reconciliation reproduces `baseline-n0.json`; comparison with a different protocol is rejected (FR-008, SC-001, SC-002)

## Phase 6: Polish

- [ ] T009 Write `specs/707-tesoreria-two-agent-review/evidence.md` and a CHANGELOG entry; confirm no `src/` change (FR-009, SC-004)
- [ ] T010 Push, keep the PR draft until T005 is done, then confirm both checks on the exact head (SC-004)

## Dependencies

T001 → T002 → T003 → T004 → T005 (owner) → T006 → T007 → T008 → T009 → T010.

## Implementation strategy

Reviewer A and the packet can be delivered now; everything after T005 waits for Codex.
