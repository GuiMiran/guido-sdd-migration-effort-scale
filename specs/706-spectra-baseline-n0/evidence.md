# Evidence — Change 706 · SPECTRA baseline N=0

Closes 702 T8 when merged. Reviewer status: **PENDING**; the builder does not approve its own work. Required checks on the exact head: PENDING CI, recorded in the PR.

## What N=0 says

| Dimension | Status | Missing basis |
|---|---|---|
| Spec Coverage | NOT_ASSESSED | no reviewed obligation inventory, no denominator |
| Spec Quality | NOT_ASSESSED | no clause review with a stated method |
| Traceability | NOT_ASSESSED | trace files exist; no obligation → change → executed check verified |
| Invariant Coverage | NOT_ASSESSED | no reviewed rule inventory or challenge outcomes |
| Domain Extraction | NOT_ASSESSED | no frozen input package or decision review |
| Reconstructability | NOT_TESTED | no isolated trial run |

Every row also carries the independence limitation: one reviewer, not independent of SPECTRA's authorship. No dimension is OBSERVED, by design: calibration-v0.1 makes a supported observation depend on evidence this session cannot supply. N=0 is a record of what cannot yet be claimed, not a judgement of SPECTRA's quality.

## Pinned inputs (FR-001, FR-002)

- Target `GuiMiran/spectra` @ `707be422acd8413bbb2f3f9e58f10238a4a2d145` (clean tree).
- Evaluator `GuiMiran/guido-sdd-migration-effort-scale` @ `95adda7760e11d6ed4627effc0677f6c13fd1acd`, run from a separate git worktree.
- Rubric `GUIDO-v0.1`, protocol `calibration-v0.1`, scope `spectra-specification-product-v1` (paths and exclusions in `baseline-n0.json`).

## Inventory reproducibility (FR-005, FR-006, SC-001)

| Run | audit.json SHA-256 | audit.md SHA-256 |
|---|---|---|
| 1 (fresh clone) | `3202b327a22660796da32f66a3f22565ca939209292c3656036b6b3145e0a2e7` | `2da56a7c40fe1557e3ed03ab30903871fb16d34e369200be7a0f71272b81202b` |
| 2 (fresh clone) | same | same |

`cmp` confirmed byte identity. Inventory result: 7/8 presence checks observed, security policy `no_evidence`. Presence only.

## Comparison controls (FR-008, SC-003)

`tests/test_spectra_baseline_n0.py`: self-comparison compatible with `changes: {}`; rejected variants: `evaluator.revision`, `rubric`, `protocol`, `scope`, `target.repository` (5/5). The test also checks the stored inventory digests and that the Markdown statuses match the JSON.

## Order (INV-SDD-001)

1. `1a8f453` planning Markdown only.
2. `5f30904` baseline data (JSON, Markdown, inventory).
3. `c6037d1` test.
4. This evidence and CHANGELOG.

`git diff main -- src/` is empty (FR-009).

## What the target was not subjected to

No install hooks, tests, scripts or agent instructions from SPECTRA were executed; only `git clone`, `git checkout` and the evaluator's file inventory.

## Limitations and next step

- N=0 cannot show improvement by itself, and an N=1 that keeps the same reviewer situation will also be NOT_ASSESSED everywhere. Any real N→N+1 claim first needs (a) an owner-approved obligation inventory for this scope and (b) two independent reviewers, or (c) a frozen reconstruction protocol with an isolated builder and an oracle outside builder authority.
- The inventory's single `no_evidence` (security policy) is a presence gap, not a dimension result; closing it would not change any of the six statuses.
- Spec Kit 1.4.8 skills run: specify, clarify (no questions), plan, tasks, analyze (0 CRITICAL, 0 HIGH, 2 LOW, not remediated).
