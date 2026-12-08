# SIAES-BASELINE-001 — Reproducible repository baseline

Issue: #10

## Purpose
Establish the evidence boundary for the first SIAES N=0 → N+1 experiment without converting file presence into a maturity score.

## Requirements
- BASE-001: A baseline identifies target repository scope and a full immutable target revision.
- BASE-002: A baseline identifies the GUIDO evaluator by full immutable revision.
- BASE-003: The six GUIDO v0.1 dimensions are represented explicitly: Spec Coverage, Spec Quality, Traceability, Invariant Coverage, Domain Extraction and Reconstructability.
- BASE-004: Insufficient evidence is represented as NOT_ASSESSED; unexecuted/invalid reconstruction is NOT_TESTED. No guessed score, level or confidence percentage is generated.
- BASE-005: Evidence references and limitations remain attached to observations.
- BASE-006: Equivalent baseline inputs produce semantically equivalent diagnostic output.
- CMP-001: N0 and N1 may be compared only when scope, rubric and protocol are compatible.
- CMP-002: Comparison reports changed observations and evidence without inferring global improvement from file counts.
- GOV-001: During an active SIAES improvement cycle, Mother/Factory/Runtime have no authority to modify the evaluator, rubric, baseline, acceptance rule or reserved oracle.
- GOV-002: Evaluator/rubric changes invalidate direct N→N+1 comparison unless both snapshots are evaluated under the same evaluator/rubric revision.
- CLAIM-001: Output is diagnostic evidence, not certification and not evidence of AGI/general agent capability.

## Acceptance examples
1. Given the same pinned Spectra revision and evaluator revision, two baseline generations preserve the same assessment semantics.
2. Given different rubric revisions, compare rejects the pair as incompatible.
3. Given missing reconstruction evidence, output says NOT_TESTED rather than failed or assigning a score.
4. Existing `guido audit` remains an inventory-only command.
