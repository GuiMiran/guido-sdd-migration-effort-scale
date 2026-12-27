# SPECTRA baseline N=0

Generated from `baseline-n0.json`. Diagnostic only; no score, level or grade.

| Field | Value |
|---|---|
| Target | `GuiMiran/spectra` @ `707be422acd8413bbb2f3f9e58f10238a4a2d145` |
| Evaluator | `GuiMiran/guido-sdd-migration-effort-scale` @ `95adda7760e11d6ed4627effc0677f6c13fd1acd` |
| Scope | `spectra-specification-product-v1` |
| Rubric / protocol | `GUIDO-v0.1` / `calibration-v0.1` |
| Captured | 2026-12-27 |
| Reviewers | 1, independent: no |

## Six dimensions

| Dimension | Status | Why nothing stronger can be said |
|---|---|---|
| domain_extraction | NOT_ASSESSED | No frozen input package and no independent decision review separating explicit rules, guesses and missing knowledge. Several fiscal and regulatory rules in the example specs are self-marked as unverified. One reviewer only, and it is not independent of SPECTRA's authorship; calibration-v0.1 requires two independent reviewers. |
| invariant_coverage | NOT_ASSESSED | No reviewed mandatory-rule inventory and no challenge or seeded-fault outcomes for this scope. One reviewer only, and it is not independent of SPECTRA's authorship; calibration-v0.1 requires two independent reviewers. |
| reconstructability | NOT_TESTED | No frozen, isolated reconstruction trial was run for this scope at this revision. An unrun trial is NOT_TESTED, not a behavioural failure (calibration-v0.1). |
| spec_coverage | NOT_ASSESSED | No owner-approved, independently reviewed obligation inventory exists for this scope (calibration-v0.1). No denominator of obligations, so missing clauses cannot be counted. One reviewer only, and it is not independent of SPECTRA's authorship; calibration-v0.1 requires two independent reviewers. The guido audit inventory shows file presence only; presence is not quality. |
| spec_quality | NOT_ASSESSED | No review of clauses for ambiguity, contradiction or testability has been performed with a stated method. One reviewer only, and it is not independent of SPECTRA's authorship; calibration-v0.1 requires two independent reviewers. The guido audit inventory shows file presence only; presence is not quality. |
| traceability | NOT_ASSESSED | Trace files exist (e.g. docs/ejemplos/contabilidad/specs/12-trace.md) but no link from a named obligation to a change and an executed check was verified at this revision. A trace declaration is not an attestation (SCALE.md). One reviewer only, and it is not independent of SPECTRA's authorship; calibration-v0.1 requires two independent reviewers. |

## Evidence inventory (presence only)

Presence only: observed 7/8, no evidence 1/8 (security policy). Not a quality signal.

| File | SHA-256 |
|---|---|
| `audit.json` | `3202b327a22660796da32f66a3f22565ca939209292c3656036b6b3145e0a2e7` |
| `audit.md` | `2da56a7c40fe1557e3ed03ab30903871fb16d34e369200be7a0f71272b81202b` |

Reproduced: 2 of 2 fresh clones produced identical bytes on 2026-12-27.

N=0 stays pinned to these revisions. A later N=1 must be produced by the same evaluator revision, rubric, protocol and scope, or both snapshots must be re-evaluated.
