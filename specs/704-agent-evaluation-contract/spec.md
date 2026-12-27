# Feature Specification: Agent evaluation contract v1 (read-only)

**Feature Branch**: `704-agent-evaluation-contract`

**Created**: 2026-12-27

**Status**: Draft — independent review PENDING

**Input**: User description: "Change 704 (issue #14): close review items 704-01..07 of planning change 703 and publish a strict, versioned, read-only agent evaluation contract (schema + metric catalog), without an MCP server or real execution. Planned-slot coverage regression 704-RC. Preserve all v0.1 behaviour. No new dependencies."

**Origin**: [#14](https://github.com/GuiMiran/guido-sdd-migration-effort-scale/issues/14), parent [#12](https://github.com/GuiMiran/guido-sdd-migration-effort-scale/issues/12), planning [#13](https://github.com/GuiMiran/guido-sdd-migration-effort-scale/pull/13) (merged as `d44f6c64b41e02aa656158b6e9dcbca815221bbb`).

**Supersedes**: draft PR [#15](https://github.com/GuiMiran/guido-sdd-migration-effort-scale/pull/15), whose first commit `37114bf05a98590e4e62d8870058e61e48fe6df9` is empty and therefore can never pass INV-SDD-001. History of #15 is preserved; it is not rewritten.

**Builder**: Claude (Claude Code session), on the owner's instruction of 2026-12-27, replacing the Copilot handoff recorded in #14. Owner confirmation in #14 is PENDING.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - An agent reads the contract without prose or a model (Priority: P1)

An external agent or assessor obtains the contract version, the metric catalog, the five outcomes, the six required quality dimensions and the coverage rules as machine-readable data, without reading documentation, running a model or touching the network.

**Why this priority**: every later step (validation, comparison, pilot) depends on a stable published vocabulary. Without it, consumers infer meanings and comparisons drift.

**Independent Test**: request the catalog through the repository's command-line entry point and check it against the published schema; no network access, no model call, no file written.

**Acceptance Scenarios**:

1. **Given** a clean checkout, **When** the catalog is requested, **Then** it states contract version `guido-agent-eval/1.0`, exactly five outcomes, exactly six required dimensions and every metric's identifier, unit, numerator, denominator and eligibility rule.
2. **Given** the same checkout, **When** the existing v0.1 audit, profile and baseline compare commands run, **Then** their outputs are identical to `main` at `d44f6c64`.

---

### User Story 2 - An assessor validates an evaluation record and sees what is missing (Priority: P1)

An assessor submits an evaluation record (receipts for planned slots) and receives either a typed rejection or a summary that separates demonstrated, failed, not evaluated, infrastructure errors, budget stops and missing slots, with coverage over every planned slot.

**Why this priority**: this is the 704-RC regression. A previous unaccepted prototype reported 3/3 = 100 % while one of four planned slots had no receipt.

**Independent Test**: validate the synthetic fixtures; each produces the expected counts, coverage and posture, and each malformed or forged fixture is rejected with a named reason.

**Acceptance Scenarios**:

1. **Given** 4 planned slots and 4 DEMONSTRATED receipts, **When** validated, **Then** planned-slot coverage is 4/4, unknown = 0, and promotion is still only "eligible for independent review", never "promoted".
2. **Given** 4 planned slots and 3 DEMONSTRATED receipts, **When** validated, **Then** planned-slot coverage is 3/4 = 75 %, unknown = 1, posture is not promotable; any evaluated-only rate is labelled with its own denominator (3) and never called coverage.
3. **Given** a receipt with outcome INFRA_ERROR or BUDGET_STOP, **When** validated, **Then** it counts as an attempt, does not count as FAILED, and the slot is not demonstrated.
4. **Given** a record with zero recorded attempts, **When** validated, **Then** every rate whose denominator is attempts is NOT_AVAILABLE, never 0 % and never 100 %.
5. **Given** two receipts with the same identity for one slot and attempt, **When** validated, **Then** the record is rejected as a duplicate.
6. **Given** a receipt whose evidence origin is self-reported but claims independent RECORDED authority, **When** validated, **Then** the record is rejected; no receipt is treated as independently authenticated by this contract.
7. **Given** a record whose security dimension shows a critical violation, with lower apparent token cost and incomplete usage telemetry, **When** summarised, **Then** the posture is BLOCKED; no other dimension, cost or efficiency figure compensates for it.

---

### User Story 3 - A reviewer compares three matched arms (Priority: P2)

A reviewer compares synthetic records for the arms NO_EXTRA_HARNESS, SDD_ONLY and GOVERNED_HARNESS and receives per-dimension differences, or a rejection naming every frozen control that differs.

**Why this priority**: the pilot is the purpose of 703, but it needs User Stories 1–2 first and remains synthetic in this change.

**Independent Test**: compare the three synthetic arm fixtures (accepted) and one fixture with a changed model (rejected).

**Acceptance Scenarios**:

1. **Given** three arm records with identical task set, model, toolset, permissions, rubric, oracle, budget and safety policy, **When** compared, **Then** the result lists each dimension per arm with counts and coverage, and no weighted total.
2. **Given** two records that differ in any frozen control, **When** compared, **Then** the comparison is rejected as non-comparable and names the controls; a permission divergence is reported as non-comparable, never silently accepted.
3. **Given** records with different contract versions or protocols, **When** compared, **Then** the comparison is rejected.

---

### User Story 4 - The owner sees the review closure and the gate evidence (Priority: P3)

The owner reads one record that maps each 704-01..07 item and each of the four PR #13 findings to its resolution, with pinned revisions, the Spec Kit execution actually performed, and the Trusted Gate observations.

**Why this priority**: governance completeness; it does not change behaviour.

**Independent Test**: every item 704-01..07 and finding F1–F4 appears in the evidence record with a status, a file and a test or an explicit PENDING.

**Acceptance Scenarios**:

1. **Given** the change is complete, **When** the evidence record is read, **Then** it lists producer/consumer revisions, governing decisions, companion changes, acceptance receipts, approval status and recovery boundary, with unknowns as PENDING.

### Edge Cases

- Outcome value outside the five, in any letter case → record rejected.
- A planned slot with a receipt for a slot that was never planned → rejected.
- Missing required dimension, or an extra dimension → rejected.
- Telemetry fields absent → usage is UNKNOWN and lowers confidence; it is never read as zero.
- Record or catalog larger than the published bound, or nested deeper than the bound → rejected without partial processing.
- Fields that claim authority (score, level, grade, approved, promoted, certified) → rejected.
- Mixed contract versions inside one record → rejected.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001 (704-01)**: The change MUST publish a traceability record with origin, producer/consumer repositories and full revisions, governing decisions, companion changes, acceptance receipts, observed result, approval and recovery boundary. Unknown fields MUST be recorded as PENDING. Private evidence and identity details MUST NOT appear.
- **FR-002 (704-02, F2)**: The contract MUST require exactly six quality dimensions: functional correctness, reliability, efficiency, auditability, security and governed autonomy. It MUST NOT define a weighted scalar or any total that combines them. Invariant and reconstruction evidence MUST be reported separately from these dimensions.
- **FR-003 (704-02)**: A critical violation in security or governed autonomy MUST set the global posture to BLOCKED regardless of every other value. Missing evidence in a required dimension MUST set the posture to PENDING at best.
- **FR-004 (704-03, F3)**: The contract MUST define exactly the outcomes DEMONSTRATED, FAILED, NOT_EVALUATED, INFRA_ERROR and BUDGET_STOP. Only FAILED is a functional failure. Invalid input is a rejected record, not an outcome.
- **FR-005 (704-03)**: The contract MUST document a proposed mapping to the v0.1 diagnostic vocabulary (OBSERVED, NOT_ASSESSED, NOT_TESTED, FAILED). The mapping MUST be labelled proposed and MUST NOT change v0.1 behaviour. Proposed mapping, for owner review: DEMONSTRATED → OBSERVED; FAILED → FAILED; NOT_EVALUATED, INFRA_ERROR and BUDGET_STOP → NOT_TESTED (behaviour not exercised); v0.1 NOT_ASSESSED has no counterpart because it means no assessment was attempted at all.
- **FR-006 (704-03)**: Summaries MUST report total attempts, eligible attempts, each outcome count and missing slots separately.
- **FR-007 (704-RC)**: Planned-slot coverage MUST be named and versioned, computed as demonstrated slots over all planned slots, and reported with the count of unknown slots. A conditional evaluated-only rate, if reported, MUST carry a distinct name and its own denominator and MUST NOT be called coverage.
- **FR-008**: Any rate with a zero denominator MUST be NOT_AVAILABLE.
- **FR-009**: Records MUST be rejected for duplicate receipt identity, unknown outcome, unplanned slot, missing or extra dimension, mixed versions, authority fields, oversize input, excessive nesting, or a self-reported receipt claiming independent authority.
- **FR-010**: This contract MUST NOT authenticate any receipt. Every receipt is at most "recorded, unauthenticated" until an independent authority exists in a separate change.
- **FR-011 (704-04, F4)**: The pilot MUST name the arms NO_EXTRA_HARNESS, SDD_ONLY and GOVERNED_HARNESS. Task set, model, toolset, permissions, rubric, oracle, budgets and safety policy are frozen; only SDD and harness discipline vary.
- **FR-012 (704-04)**: Comparison MUST be rejected when any frozen control, the contract version or the protocol differs, and MUST name every differing control. Only synthetic, labelled fixtures are used in this change.
- **FR-013 (704-05)**: The evidence record MUST state the Spec Kit version, source commit, integration and every Spec Kit command actually invoked, with limitations.
- **FR-014 (704-06)**: The evidence record MUST document the active ruleset on `main`, its required checks and bypass list as observed, and the observed negative control (PR #15 blocked by a failing INV-SDD-001). This change MUST NOT modify rulesets, workflows or the change checker.
- **FR-015 (704-07)**: The unaccepted 703 prototype MUST NOT be copied. The implementation MUST be written against this specification and its own tests.
- **FR-016**: All v0.1 behaviour (audit, profile, compare, baseline schema `siaes-baseline/0.1`) MUST remain unchanged.
- **FR-017**: No new runtime or test dependency, no network access, no model call, no file write by the new commands, no MCP server.
- **FR-018 (F1)**: The traceability record of FR-001 MUST also cover the SPECTRA interoperability initiative ([spectra#75](https://github.com/GuiMiran/spectra/issues/75)), the Runtime boundary and the proposed private verifier, as PENDING where not delivered.

### Key Entities

- **Contract**: version, outcomes, dimensions, metric catalog, bounds, proposed v0.1 mapping.
- **Metric**: identifier, version, unit, numerator, denominator, eligibility, interpretation.
- **Evaluation record**: contract version, protocol, frozen controls, arm, planned slots, receipts.
- **Receipt**: slot, attempt, outcome, per-dimension observations, usage telemetry, evidence origin.
- **Summary**: counts per outcome, planned-slot coverage, unknown slots, per-dimension status, posture.
- **Posture**: BLOCKED, PENDING or ELIGIBLE_FOR_INDEPENDENT_REVIEW. There is no "promoted".

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100 % of the seven 704-RC regression cases plus the critical-violation case give the expected result, each with a recorded failing run before the implementation and a passing run after.
- **SC-002**: The 3-of-4 fixture reports coverage 75 % with 1 unknown slot; no output anywhere reports 100 % for it.
- **SC-003**: 100 % of the malformed and forged fixtures are rejected with a named reason, and none is partly accepted.
- **SC-004**: The existing test suite and repository verification pass unchanged, and v0.1 outputs on the pinned inputs are byte-identical to `main`.
- **SC-005**: Each of the items 704-01..07 and the findings F1–F4 is traceable to a requirement, a task, a file and a test or a PENDING entry.
- **SC-006**: Both required checks (GUIDO verification, INV-SDD-001) pass on the exact head of the pull request.

## Assumptions

- The project constitution in `.specify/memory/constitution.md` is the unfilled Spec Kit template; AGENTS.md, SCALE.md and docs/sdd-change-policy.md act as governing principles.
- Spec Kit tooling (`.specify/`, `.claude/skills/`) stays local and uncommitted in this change, so the first commit contains planning Markdown only; committing the integration is a separate decision for the owner.
- "Independent technical verification" means CI on the exact head plus review by someone other than the builder; the builder never marks its own work accepted.
- Bounds default to 1 MiB per record, 1,000 receipts and nesting depth 8; these are revisable in review.
- Remaining scope after this change: MCP adapter, private verifier, authenticated receipts, live Vía Libre pilot, provider spend.
