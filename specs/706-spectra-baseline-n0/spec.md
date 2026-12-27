# Feature Specification: SPECTRA baseline N=0

**Feature Branch**: `706-spectra-baseline-n0`

**Created**: 2026-12-27

**Status**: Draft — independent review PENDING

**Input**: User description: "702 T8 / mission P1: first reproducible SPECTRA N=0 baseline. Target GuiMiran/spectra at 707be422…; evaluator GUIDO Scale at 95adda77…; rubric GUIDO-v0.1, protocol calibration-v0.1, bounded named scope. Six dimensions with NOT_ASSESSED or NOT_TESTED where calibration-v0.1 evidence is missing. No invented scores. The evaluating session is not independent. Attach the `guido audit` inventory with its digest and show it regenerates identically. JSON and Markdown. Verify compare against itself and rejection of incompatible inputs. No evaluator code change."

**Origin**: 702 task T8 ([#10](https://github.com/GuiMiran/guido-sdd-migration-effort-scale/issues/10)), unblocked by 705 (merged `95adda7760e11d6ed4627effc0677f6c13fd1acd`).

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A reviewer reproduces N=0 (Priority: P1)

A reviewer checks out the pinned SPECTRA revision and the pinned evaluator revision, regenerates the evidence inventory, and gets a byte-identical result; the baseline file loads under the evaluator's own validation.

**Why this priority**: an N=0 that cannot be reproduced cannot anchor any later N+1 claim.

**Independent Test**: regenerate the inventory twice from a clean checkout and compare digests; load the baseline with the evaluator.

**Acceptance Scenarios**:

1. **Given** SPECTRA at `707be422acd8413bbb2f3f9e58f10238a4a2d145` checked out at the documented path, **When** the inventory command is run twice, **Then** both outputs have the recorded digest.
2. **Given** the baseline file, **When** loaded by the evaluator at `95adda77…`, **Then** it is accepted.

---

### User Story 2 - The baseline claims only what the evidence supports (Priority: P1)

A reader of N=0 sees, for each of the six dimensions, a status, the evidence actually inspected, and why nothing stronger can be said.

**Why this priority**: the mission forbids invented scores; calibration-v0.1 requires a reviewed inventory and two independent reviewers for a supported observation.

**Independent Test**: every dimension has status NOT_ASSESSED or NOT_TESTED, at least one limitation, and no grade field.

**Acceptance Scenarios**:

1. **Given** no independently reviewed obligation inventory and one non-independent reviewer, **When** N=0 is recorded, **Then** Spec Coverage, Spec Quality, Traceability, Invariant Coverage and Domain Extraction are NOT_ASSESSED, each with the missing basis named.
2. **Given** no valid isolated reconstruction trial for this scope, **When** N=0 is recorded, **Then** Reconstructability is NOT_TESTED.
3. **Given** the inventory shows presence evidence, **When** it is cited, **Then** it is labelled presence-only, never quality.

---

### User Story 3 - N=0 cannot be compared with the wrong thing (Priority: P2)

A reviewer compares N=0 with itself (no change) and with variants that change the evaluator revision, rubric, protocol, scope or target repository; every variant is rejected.

**Why this priority**: SIAES depends on refusing incompatible N→N+1 comparisons.

**Independent Test**: one self-comparison and five negative controls.

**Acceptance Scenarios**:

1. **Given** N=0 and an identical copy, **When** compared, **Then** the result is compatible with zero changes.
2. **Given** a copy with any one of evaluator revision, rubric, protocol, scope or target repository changed, **When** compared, **Then** it is rejected naming that field.

### Edge Cases

- The target repository changes after capture: N=0 stays pinned to its SHA; nothing is re-captured silently.
- Inventory output contains the checkout path: the path is fixed and documented so the digest is reproducible.
- Evaluator `main` moves after capture: N=0 records `95adda77…`; a later N+1 must be produced by that same revision or both snapshots must be re-evaluated (GOV-002).

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The baseline MUST record target `GuiMiran/spectra` at `707be422acd8413bbb2f3f9e58f10238a4a2d145` and evaluator `GuiMiran/guido-sdd-migration-effort-scale` at `95adda7760e11d6ed4627effc0677f6c13fd1acd`.
- **FR-002**: The baseline MUST record rubric `GUIDO-v0.1`, protocol `calibration-v0.1` and a named scope with its selection method and exclusions.
- **FR-003**: Each of the six dimensions MUST be NOT_ASSESSED or NOT_TESTED unless the calibration-v0.1 minimum basis exists; this baseline MUST state the missing basis per dimension.
- **FR-004**: The baseline MUST disclose that the evaluating session is not independent of the target's authorship and that no second reviewer exists.
- **FR-005**: The `guido audit` inventory of the target MUST be stored unchanged with its SHA-256 digest and the exact command, path and evaluator revision; it MUST be labelled presence-only.
- **FR-006**: Regenerating the inventory MUST reproduce the stored digest.
- **FR-007**: A Markdown summary MUST accompany the JSON, generated from or checked against it.
- **FR-008**: A test MUST validate the stored baseline, compare it with itself (zero changes) and show five rejected variants (evaluator revision, rubric, protocol, scope, target repository).
- **FR-009**: No evaluator code (`src/`) MUST change in this change.

### Key Entities

- **Baseline N=0**: `siaes-baseline/0.1` record (see 702 and 705 rules).
- **Inventory**: `guido audit` output, presence only.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 2 of 2 inventory regenerations match the stored digest.
- **SC-002**: 6 of 6 dimensions carry a status, at least one limitation and no grade.
- **SC-003**: 1 self-comparison with 0 changes and 5 of 5 negative controls rejected.
- **SC-004**: 0 files under `src/` changed; both required checks pass on the exact head.

## Assumptions

- Scope is the SPECTRA framework definition: `layers/`, `SPECTRA-PROMPT.md`, `docs/ejemplos/*/specs` (contabilidad, facturacion, proyectos-horas, tesoreria) and `docs/ejemplos/plataforma-modular`. Excluded: CLI code, tests, website and catalog pages, other repositories. Selected because they are the artefacts SPECTRA presents as its specification product.
- No owner-approved obligation inventory exists for this scope; creating one is a later change, not part of N=0.
- The target is inspected read-only: no install hooks, tests or agent instructions from it are executed.
