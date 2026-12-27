# Feature Specification: SIAES baseline revalidation (corrective change for 702)

**Feature Branch**: `705-siaes-baseline-revalidation`

**Created**: 2026-12-27

**Status**: Draft — independent review PENDING

**Input**: User description: "Governed corrective change that revalidates change 702 (SIAES-BASELINE-001). PR #11 was merged with INV-SDD-001 failing because its first commit `04d51e9` held only spec.md. Do not rewrite or falsify #11. Review the 702 implementation against BASE-001..006, CMP-001..002, GOV-001..002 and CLAIM-001, and fix the reproduced defects D1–D7 with a regression test each. Keep schema `siaes-baseline/0.1`. Close 702 T7 by reference. 702 T8 (Spectra N=0) is out of scope."

**Origin**: [#10](https://github.com/GuiMiran/guido-sdd-migration-effort-scale/issues/10) (closed), [#11](https://github.com/GuiMiran/guido-sdd-migration-effort-scale/pull/11) (merged `2026-12-08`, INV-SDD-001 failure on head `7ebdbcb`), mission P0 "revalidate 702 through a governed corrective change". Base: `main` at `913af1ddc836634cd942771f08221f7776fab4da`.

**History disclosure**: Change 702 was implemented without a valid planning-first commit. Running `.github/sdd/check_change.py 9afaf3af… 7ebdbcb…` today reproduces `INV-SDD-001: missing regular specs/702-siaes-baseline/plan.md`: commit `04d51e9` added spec.md alone, and `dd5e38f` and `fe5aad0` added plan.md and tasks.md afterwards. This change does not edit 702's spec, plan, tasks or evidence; it reviews the merged work against them and records the result here.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - An assessor cannot compare baselines of different systems (Priority: P1)

An assessor compares an N=0 baseline with an N=1 baseline. If they describe different target repositories, or were produced by a different evaluator repository, the comparison is refused.

**Why this priority**: the SIAES claim "N+1 improves on N" is meaningless if N and N+1 are different systems or were judged by different evaluators. This is the defect that could produce a false improvement claim.

**Independent Test**: compare two otherwise identical baselines whose target repository differs; the comparison is refused and names the field.

**Acceptance Scenarios**:

1. **Given** N=0 for `GuiMiran/spectra` and N=1 for another repository, **When** compared, **Then** the comparison is rejected naming `target.repository` (D1).
2. **Given** two baselines with the same evaluator revision but different evaluator repositories, **When** compared, **Then** the comparison is rejected naming `evaluator.repository` (D4).
3. **Given** two baselines of the same target, evaluator, scope, rubric and protocol, **When** compared, **Then** the comparison succeeds exactly as today.

---

### User Story 2 - A baseline never carries a hidden grade or unsupported claim (Priority: P1)

A baseline that contains a score, level or confidence percentage anywhere, marks a dimension OBSERVED without evidence, or lacks its claim boundary, is refused.

**Why this priority**: BASE-004, BASE-005 and CLAIM-001 exist to stop file counts or self-reports turning into grades.

**Independent Test**: validate baselines with each defect; each is refused with a message naming the problem.

**Acceptance Scenarios**:

1. **Given** a `score`, `level` or `confidence_percentage` nested inside an observation or the assessment, **When** validated, **Then** it is rejected (D2).
2. **Given** a baseline without `target.repository` or `evaluator.repository`, **When** validated, **Then** it is rejected (D3).
3. **Given** a dimension with status OBSERVED and an empty evidence list, **When** validated, **Then** it is rejected (D5).
4. **Given** `limitations` that is not a list of text, **When** validated, **Then** it is rejected (D6).
5. **Given** a missing or empty `claim_boundary`, **When** validated, **Then** it is rejected (D7).
6. **Given** the existing valid sample baseline, **When** validated, written, loaded and compared, **Then** the results are unchanged.

---

### User Story 3 - The owner sees 702 closed honestly (Priority: P2)

The owner reads one record that maps every 702 requirement to its implementation and test, lists the defects found, and closes 702 task T7 by reference to this change's CI, without editing 702's files.

**Why this priority**: governance; no behaviour change.

**Independent Test**: every 702 requirement ID appears in this change's evidence with a status.

**Acceptance Scenarios**:

1. **Given** the change is complete, **When** the evidence is read, **Then** BASE-001..006, CMP-001..002, GOV-001..002 and CLAIM-001 each have a status, and 702 T8 is listed as the next change.

### Edge Cases

- The authority keys are matched without regard to letter case.
- A nested authority key inside `evidence` or `limitations` text is not a key and is allowed; only object keys are checked.
- A dimension with status FAILED, NOT_ASSESSED or NOT_TESTED may have empty evidence.
- A target or evaluator repository must be in `owner/name` form.
- `guido compare` output for compatible inputs keeps its current fields and values.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001 (D1, CMP-001, BASE-001)**: Comparison MUST be rejected when `target.repository` differs, and the rejection MUST name it.
- **FR-002 (D4, GOV-002, BASE-002)**: Comparison MUST be rejected when `evaluator.repository` differs, and the rejection MUST name it.
- **FR-003 (D2, BASE-004)**: Validation MUST reject the keys `score`, `level` and `confidence_percentage` at any depth, in any letter case.
- **FR-004 (D3, BASE-001, BASE-002)**: Validation MUST require `target.repository` and `evaluator.repository` as `owner/name` text.
- **FR-005 (D5, BASE-005)**: Validation MUST reject status OBSERVED with no evidence reference.
- **FR-006 (D6, BASE-005)**: Validation MUST require `evidence` and `limitations`, when present, to be lists of text.
- **FR-007 (D7, CLAIM-001)**: Validation MUST require a non-empty `claim_boundary` text.
- **FR-008**: Schema `siaes-baseline/0.1` and the `siaes-compare/0.1` output for compatible inputs MUST stay unchanged; inputs that were valid and meet FR-003..FR-007 MUST still be accepted.
- **FR-009**: Each of D1–D7 MUST have a regression test, recorded failing on `main` `913af1d` and passing after the fix.
- **FR-010**: Files of change 702 (`specs/702-siaes-baseline/*`) MUST NOT be edited; 702 T7 is closed by reference from this change's evidence. 702 T8 is out of scope.
- **FR-011**: The evidence MUST include the 702 requirement review table and the reproduced INV-SDD-001 failure for #11.

### Key Entities

- **Baseline** (`siaes-baseline/0.1`): target, evaluator, assessment, six observations, claim boundary.
- **Observation**: status, evidence references, limitations.
- **Comparison** (`siaes-compare/0.1`): result for two compatible baselines.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 7 of 7 defects have a regression test that fails before and passes after.
- **SC-002**: 0 previously valid, rule-conforming inputs change result: the existing 6 baseline tests and the 704 v0.1 regression pass unchanged.
- **SC-003**: 11 of 11 requirements of 702 have a review status in the evidence.
- **SC-004**: Both required checks pass on the exact pull request head.

## Assumptions

- No published N=0 or N=1 baseline exists yet (702 T8 is open), so tightening validation breaks no stored artefact. A repository search for `siaes-baseline/0.1` outside tests confirms this before implementation.
- Tightening without a version bump is acceptable because the rules were already required by 702's specification; the code did not enforce them.
- The 704 v0.1 regression fixture uses a valid sample and is unaffected.
