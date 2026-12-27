# Feature Specification: Tesorería two-agent review (reviewed N=0)

**Feature Branch**: `707-tesoreria-two-agent-review`

**Created**: 2026-12-27

**Status**: Draft — independent review PENDING

**Input**: User description: "First reviewed assessment of SPECTRA with two independent agent reviewers on the bounded Tesorería scope at spectra 707be422, using the owner-approved inventory O-01..O-14. Two reviewers from different providers (a fresh Claude agent and OpenAI Codex run by the owner), without the builder's notes or each other's output, receive only a frozen packet and each return a valid report. Reconciliation rules fixed before reading reports. Reports stored unchanged with digests. Result: reviewed N=0 for Tesorería under its own protocol, which N=1 must repeat. Independence limits disclosed. No src/ change."

**Origin**: mission P1/P2 bridge; owner decision on 2026-12-27 to use "two outside agents" and approval of [inventory.md](inventory.md).

## Clarifications

### Session 2026-12-27

- Q: Which tool should be the second, outside reviewer? → A: OpenAI Codex, run by the owner ("Si lo que pruebe codex"); reviewer A is a fresh Claude agent.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Two reviewers assess the same packet blind (Priority: P1)

Two reviewers from different providers receive the same frozen packet and return their own report without seeing the other's or the builder's notes: reviewer A is a new Claude agent with a fresh context; reviewer B is OpenAI Codex, run by the owner outside this session.

**Why this priority**: calibration-v0.1 makes a supported observation depend on two independent reviews; N=0 had none.

**Independent Test**: both reports exist, validate against `auditor/report-schema.json`, cite only paths in the packet, and their digests are recorded.

**Acceptance Scenarios**:

1. **Given** the frozen packet, **When** each reviewer runs, **Then** each returns one report JSON that validates against the schema.
2. **Given** a report, **When** its evidence is checked, **Then** every cited path exists in the packet; unknown paths are recorded as reviewer errors, not corrected.

---

### User Story 2 - Reconciliation follows rules fixed in advance (Priority: P1)

The builder reconciles the two reports with rules written in this spec before any report is read, and publishes the agreement count with its denominator.

**Why this priority**: rules chosen after seeing results could be bent to make the outcome look better.

**Independent Test**: applying the rules mechanically to the two stored reports reproduces the reconciled baseline.

**Acceptance Scenarios**:

1. **Given** both reviewers mark a dimension OBSERVED with evidence that exists in the packet, **When** reconciled, **Then** the baseline marks it OBSERVED and keeps both rationales.
2. **Given** any other combination, **When** reconciled, **Then** the baseline marks it NOT_ASSESSED and records both statuses and rationales.
3. **Given** a documentation review, **When** reconciled, **Then** Reconstructability is NOT_TESTED regardless of reviewer output.
4. **Given** per-obligation outcomes and the six dimension statuses, **When** agreement is reported, **Then** it is stated as matching decisions over comparable decisions, for example 14/20, never as a bare percentage.

---

### User Story 3 - The result can be repeated for N=1 and by an outsider (Priority: P2)

The owner can rerun the same protocol for N=1, or hand the packet to an external reviewer (Copilot, Codex), and compare.

**Independent Test**: the packet, reviewer instructions and reconciliation rules are stored with digests; the reconciled baseline compares cleanly with itself and rejects a different protocol.

**Acceptance Scenarios**:

1. **Given** the stored packet, **When** an outsider reviews it, **Then** they need nothing beyond the packet and the instructions file.
2. **Given** the reconciled baseline, **When** compared with a copy under another protocol, **Then** comparison is rejected.

### Edge Cases

- A reviewer returns invalid JSON or fails the schema: the run is recorded as invalid and retried once with the same instructions; a second failure leaves that reviewer's decisions NOT_ASSESSED, never filled in by the builder.
- A reviewer claims to have run tests or authenticated evidence: the claim is recorded as unsupported and does not count as evidence.
- A reviewer cites a path outside the packet: that evidence item does not count.
- Reviewers disagree on an obligation outcome: both values are kept; the reconciled outcome is NOT_EVALUATED.
- Optional obligations (O-03, O-09) count in the denominator but cannot block anything.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The packet MUST contain the Tesorería specs from spectra `707be422…` with per-file SHA-256, the approved inventory, SCALE.md, docs/calibration-v0.1.md, auditor/report-schema.json, auditor/prompts/review.md and a reviewer instructions file; nothing else.
- **FR-002**: Reviewer A MUST be a new Claude agent with a fresh context; reviewer B MUST be OpenAI Codex run by the owner (owner decision, 2026-12-27: "lo que pruebe codex"). Neither may access the builder's notes, the other reviewer's output or repository history. Until reviewer B's report is stored, every reconciled decision stays NOT_ASSESSED / NOT_EVALUATED.
- **FR-003**: Each report MUST be stored byte-for-byte as returned, with its SHA-256, the model identifier and the run date.
- **FR-004**: Reconciliation MUST apply the rules of User Story 2 and the Edge Cases exactly; no other judgement by the builder.
- **FR-005**: Agreement MUST be reported as matching over comparable decisions, separately for the 14 obligations and the 6 dimensions.
- **FR-006**: The reconciled result MUST be a `siaes-baseline/0.1` record with scope `spectra-tesoreria-specs-v1`, rubric `GUIDO-v0.1`, protocol `calibration-v0.1/two-agent-blind-v1`, and the reviewer identities in an `independence` section.
- **FR-007**: The independence limitation (reviewer A shares the builder's provider; reviewer B is run by the owner, not by an independent third party) MUST appear in the baseline and its summary.
- **FR-008**: A test MUST check report schema validity, digests, mechanical reconciliation and comparison behaviour.
- **FR-009**: No file under `src/` MUST change.

### Key Entities

- **Packet**: frozen inputs for reviewers.
- **Reviewer report**: `auditor/report-schema.json` instance.
- **Reconciliation**: rule application with agreement counts.
- **Reviewed baseline**: `siaes-baseline/0.1` record for the Tesorería scope.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 2 of 2 reports validate against the schema (after at most one retry each).
- **SC-002**: Recomputing the reconciliation from the stored reports reproduces the baseline exactly.
- **SC-003**: Agreement is published for 14 obligation decisions and 6 dimension decisions, each with its denominator.
- **SC-004**: 0 files under `src/` changed; both required checks pass on the exact head.

## Assumptions

- Reviewer A is launched from this Claude session (model Sonnet); it shares a provider with the builder. Reviewer B (Codex) is from another provider and is run by the owner because this session has no OpenAI credentials and must not ask for them.
- The reviewers read files only inside the packet folder; this is instructed, not technically enforced, and is disclosed.
- A reviewed N=0 for Tesorería does not replace the repository-wide N=0 of change 706; it is a separate, narrower baseline.
