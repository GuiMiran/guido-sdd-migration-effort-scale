# Evidence — Change 705 · Revalidation of change 702

Base: `main` at `913af1ddc836634cd942771f08221f7776fab4da`. Reviewer status: **PENDING**; the builder (Claude) does not approve its own work. Required checks on the exact PR head: PENDING CI, recorded in the PR.

## History of 702 (not rewritten)

- PR #11 merged on 2026-12-08 with GUIDO verification green and INV-SDD-001 red.
- Reproduced on 2026-12-27: `python3 -I .github/sdd/check_change.py 9afaf3af43228d2adc7e6d26f956eaee1050f929 7ebdbcb…` → `INV-SDD-001: missing regular specs/702-siaes-baseline/plan.md`.
- Cause: first commit `04d51e9` added only `spec.md`; `dd5e38f` added `plan.md` and `fe5aad0` added `tasks.md`.
- No file under `specs/702-siaes-baseline/` is edited by this change. Its `evidence.md` still says "PENDING CI"; that statement is historical and is superseded by this record, not corrected in place.

## Review of 702 requirements

| 702 requirement | Before 705 | Defect | After 705 | Test |
|---|---|---|---|---|
| BASE-001 target scope and revision | revision checked; repository not required | D3 | repository required, `owner/name` | `test_d3_requires_repository_identities` |
| BASE-002 evaluator revision | revision checked; repository not required | D3 | repository required | `test_d3_requires_repository_identities` |
| BASE-003 six dimensions | enforced | — | unchanged | `test_round_trip_is_semantically_reproducible` |
| BASE-004 no guessed grade | top-level keys only | D2 | any depth, any case | `test_d2_rejects_nested_grade_keys` |
| BASE-005 evidence and limitations attached | evidence type only | D5, D6 | OBSERVED needs evidence; text lists | `test_d5_observed_requires_evidence`, `test_d6_limitations_must_be_text_list` |
| BASE-006 reproducible output | enforced | — | unchanged | `test_round_trip_is_semantically_reproducible` |
| CMP-001 compatible comparison | scope, rubric, protocol | D1 | plus target repository | `test_d1_compare_rejects_other_target_repository` |
| CMP-002 delta without global inference | enforced | — | unchanged | `test_compare_preserves_evidence_delta` |
| GOV-001 no write authority for Mother/Factory/Runtime | documented in docs/siaes-baseline.md; not enforceable in code | — | unchanged; remains a process control | review |
| GOV-002 evaluator change invalidates comparison | revision only | D4 | plus evaluator repository | `test_d4_compare_rejects_other_evaluator_repository` |
| CLAIM-001 diagnostic, not certification | not enforced | D7 | claim boundary required | `test_d7_requires_claim_boundary` |

11 of 11 requirements reviewed (SC-003). 702 task T7 ("run GUIDO verification and capture evidence") is closed by this change's CI on the exact head. 702 task T8 (first pinned Spectra N=0) remains open and is the next change.

## RED / GREEN (FR-009, SC-001)

| Commit | Result |
|---|---|
| `a8bd913f4783b64af1711dfe0902f4c35490b6b0` | Planning Markdown only |
| `f61949c55c9bf25f01896c1ff44a4e587d229438` | 50 tests, **7 failures**: exactly `test_d1`–`test_d7`; the other 43 pass |
| `c58e5812a821ec73518680d70ccaf6f7ea83244c` | 50 tests, **OK** |

The analysis findings U1 and U2 are covered inside `test_d2` (an authority word in free text stays valid) and `test_d5` (NOT_TESTED, NOT_ASSESSED and FAILED with empty evidence stay valid).

## Unchanged behaviour (FR-008, SC-002)

- The six original baseline tests pass without edits.
- The 704 regression `test_audit_and_baseline_compare_unchanged` passes, so `siaes-compare/0.1` output for compatible inputs is unchanged.
- No stored baseline exists: repository search for `siaes-baseline/0.1` found it only in `baseline.py` and tests.

## Commands

```sh
python -m pip install -r requirements-ci.txt
PYTHONPATH=src python -m unittest discover -s tests -v
python scripts/verify_repository.py
python3 -I .github/sdd/check_change.py 913af1ddc836634cd942771f08221f7776fab4da HEAD
```

Python 3.10.20. Spec Kit 1.4.8 (commit `4ffb98d96e958f51492544e31a6edeee2f029cfd`, integration claude): `speckit-specify`, `speckit-clarify` (no questions), `speckit-plan`, `speckit-tasks`, `speckit-analyze` (0 CRITICAL, 1 MEDIUM, 2 LOW; covered in tests, planning not edited).

## Limitations

- GOV-001 is a process rule; no code can stop a writer with repository access from editing the evaluator. It depends on the Trusted Gate and review.
- Tightening validation without a version bump would reject any older lax baseline; none exists today.
- No Spectra N=0 is produced here.
