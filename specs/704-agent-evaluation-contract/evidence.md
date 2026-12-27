# Evidence — Change 704 · Agent evaluation contract 1.0

Issue: [#14](https://github.com/GuiMiran/guido-sdd-migration-effort-scale/issues/14). Parent: #12. Supersedes draft #15.
Reviewer status: **PENDING**. The builder (Claude) does not approve its own work.
Required checks on the exact PR head: PENDING CI (recorded in the PR, not here, so this file is not edited after the fact).

## Traceability record (704-01, F1)

| Field | Value |
|---|---|
| Origin | #14 (owner Guido Miranda); builder changed from Copilot to Claude on the owner's instruction in chat, 2026-12-27. Owner confirmation in #14: PENDING |
| Producer | `GuiMiran/guido-sdd-migration-effort-scale`, base `d44f6c64b41e02aa656158b6e9dcbca815221bbb`, branch `704-agent-evaluation-contract` |
| Consumers | SPECTRA `GuiMiran/spectra` at `707be422acd8413bbb2f3f9e58f10238a4a2d145` (main, observed 2026-12-27): no consumer change in this PR. Runtime `GuiMiran/guido-autonomous-runtime`: no change; remains the only executor. Private verifier: not delivered, PENDING |
| Decisions | SPECTRA interoperability initiative [spectra#75](https://github.com/GuiMiran/spectra/issues/75): PENDING, not resolved here. Governing rule: INV-SDD-001 (`docs/sdd-change-policy.md`). Contract version `guido-agent-eval/1.0`, status PROPOSED |
| Companion changes | None required. Draft #15 should be closed as superseded by the owner |
| Acceptance | Tests in `tests/test_agent_eval.py`; CI on exact head PENDING; independent technical review PENDING |
| Observed result | Local: 43/43 tests pass; repository verifier PASS (see below). Not an independent result |
| Approval | None. Owner is the final merge decision |
| Recovery | All new files are additive; revert the branch commits. No data migration, release, ruleset or workflow change |

## Review closure

| Item | Resolution | Where | Test |
|---|---|---|---|
| 704-01 / F1 traceability | Record above, unknowns PENDING | this file | — (review) |
| 704-02 / F2 non-compensating vector | Six required dimensions, no aggregate, critical violation blocks | catalog `dimensions`, `posture`; `agent_eval.summarise` | `test_critical_violation_is_not_compensated`, `test_exactly_five_outcomes_and_six_dimensions` |
| 704-03 / F3 exact outcomes | Five outcomes, proposed v0.1 mapping, attempts counted | catalog `outcomes`, `v01_mapping`; docs/agent-evaluation-contract.md | `test_infra_error_is_not_a_failure`, `test_budget_stop_is_not_a_failure`, `test_rejections` |
| 704-04 / F4 matched pilot | Three named arms, eight frozen controls, synthetic only | catalog `pilot`; `agent_eval.compare`; `examples/agent-eval/arm-*.json` | `CompareTests` |
| 704-05 Spec Kit | Real execution, see below | — | — |
| 704-06 Trust gate | Observed, see below; not modified | — | — |
| 704-07 Candidate review | The unaccepted 703 prototype was never available to this session and nothing was copied from it. Code was written from spec.md and data-model.md | `src/guido_auditor/agent_eval.py` | — (review) |
| 704-RC | Coverage over 4 planned slots: 3/4 = 0.75, unknown 1, PENDING | `agent_eval.summarise` | `test_3_of_4_is_75_percent_not_100` and the other `RegressionRCTests` |

## Requirement → task → file → test → result

| Requirement | Task | File | Test | Local result |
|---|---|---|---|---|
| FR-002, FR-004, FR-005, FR-007 | T003 | `auditor/agent-eval-1.0.catalog.json` | `CatalogTests` | PASS |
| FR-009, FR-011 | T004 | `auditor/agent-eval-1.0.schema.json` | `test_schema_is_valid_and_fixtures_conform` | PASS |
| FR-012 | T005 | `examples/agent-eval/*.json` (all `synthetic: true`) | `CompareTests` | PASS |
| FR-016, SC-004 | T008 | `examples/agent-eval/v01-regression-expected.json` (captured from `d44f6c64` code) | `test_audit_and_baseline_compare_unchanged` | PASS |
| FR-006, FR-008, SC-001 | T010, T014 | `agent_eval.summarise` | `test_4_of_4`, `test_zero_attempts` | PASS |
| FR-007, SC-002 | T011 | `agent_eval.summarise` | `test_3_of_4_is_75_percent_not_100` | PASS |
| FR-004 | T012, T013 | `agent_eval.summarise` | `test_infra_error_is_not_a_failure`, `test_budget_stop_is_not_a_failure` | PASS |
| FR-009 | T015 | `agent_eval.validate` | `test_duplicate_receipt` | PASS |
| FR-010 | T016 | `agent_eval.validate` | `test_forged_recorded_evidence` | PASS |
| FR-003 | T017 | `agent_eval.summarise` | `test_critical_violation_is_not_compensated` | PASS |
| FR-009, SC-003 | T018 | `agent_eval.parse_bytes`, `validate` | `test_rejections`, `test_bounds`, `test_thousand_receipts_under_one_second` | PASS |
| FR-011, FR-012 | T020, T021 | `agent_eval.compare` | `CompareTests` | PASS |
| FR-017 | T022 | `src/guido_auditor/cli.py` (new `agent-eval` subcommand only) | `CliTests` | PASS |
| FR-001, FR-013, FR-014, FR-015, FR-018, SC-005 | T024 | this file | review | PENDING REVIEW |
| SC-006 | T027 | PR checks | GUIDO verification, INV-SDD-001 | PENDING CI |

## Commit order (INV-SDD-001)

1. `62f030be961853a7459ebd607a9a2f4e4bb1f723`: planning Markdown only.
2. `95a5ede1e400a37ecb652d29fc10d1050e89d9cb`: schema, catalog, fixtures, v0.1 reference outputs. No code.
3. `41d4839f15c4b7442dacee66cf9ffb9c6a134685`: tests only (RED).
4. `215613628a390ce0712ffa01f8c4709eb5460a76`: implementation and CLI (GREEN), plus one test correction.
5. This commit: docs, CHANGELOG, evidence.

## RED / GREEN

- RED at `41d4839`: `ImportError: cannot import name 'agent_eval' from 'guido_auditor'`; 22 tests run, 1 error (the new module). The 21 v0.1 tests passed.
- First GREEN attempt: 42/43; `test_three_matched_arms` failed because the test banned the word "total", which also matched the per-arm attempt count `attempts.total`. The test was too broad, not the code. It was corrected in `2156136` to check what FR-002 requires: no ranking, weighting or aggregate across arms or dimensions, and only the expected keys. This correction is disclosed here and in the commit message.
- GREEN at `2156136`: 43/43 tests pass.

## Commands and environment

```sh
python -m pip install -r requirements-ci.txt          # jsonschema==4.23.0, unchanged
PYTHONPATH=src python -m unittest discover -s tests -v
python scripts/verify_repository.py
```

- Python 3.10.20 (uv-managed venv), Linux. Same Python minor as CI.
- Before change, clean clone of main `d44f6c64`: 21 tests OK; verifier `PASS: 3 JSON files, 1 diagnostic reports, 34 Markdown files` (3 + 18 new JSON = 21; 34 + 10 new Markdown = 44).
- After change, clean clone of this branch: 43 tests OK; verifier `PASS: 21 JSON files, 1 diagnostic reports, 44 Markdown files`.
- Correction: an earlier draft of this file gave counts taken in the working copy, which also contained the uncommitted `.specify/` and `.claude/skills/` folders. The clean-clone figures above replace them.

## Spec Kit (704-05)

- Version 1.4.8, installed with `uv tool install "specify-cli @ git+https://github.com/github/spec-kit.git@4ffb98d96e958f51492544e31a6edeee2f029cfd"`.
- Initialised with `specify init --here --force --non-interactive --integration claude`; integration `claude`, skills mode, script `sh`.
- Skills registered in the Claude Code session and invoked in order: `speckit-specify`, `speckit-clarify` (no questions needed; FR-005 mapping made explicit), `speckit-plan` (ran `setup-plan.sh`), `speckit-tasks` (ran `setup-tasks.sh`), `speckit-analyze` (0 CRITICAL, 1 HIGH, 3 MEDIUM, 3 LOW; all seven remediated with the owner's approval before the first commit).
- Limitations: `.specify/` and `.claude/skills/` are not committed, so a reviewer cannot replay the exact local integration from this branch alone; the constitution file is the unfilled template; the v1.4.8 tag-to-commit mapping was not cross-checked because the GitHub API for github/spec-kit was not reachable from this session.

## Trusted Gate (704-06)

Observed 2026-12-27 through the GitHub REST API; this change does not modify any ruleset, workflow or `.github/` file.

- Ruleset `30157644` "GUIDO Trusted Gate - main": enforcement `active`, target `refs/heads/main`, `bypass_actors: []`.
- Rules: deletion blocked, non-fast-forward blocked, pull request required (0 approvals, review threads must be resolved, stale reviews dismissed), required status checks `GUIDO verification` and `INV-SDD-001`, strict.
- Classic branch protection on `main`: none (HTTP 404); the ruleset is the active control.
- Negative control observed: draft #15 head `37114bf05a98590e4e62d8870058e61e48fe6df9` has `GUIDO verification` success and `INV-SDD-001` failure, and GitHub reports `mergeable_state: blocked`. A direct push to `main` was not attempted (owner chose the non-destructive control).

## Limitations

- Every fixture is synthetic; no real trial, model call or provider spend.
- No receipt is authenticated; posture ELIGIBLE_FOR_INDEPENDENT_REVIEW grants nothing.
- Not delivered: MCP adapter, private verifier, authenticated receipts, live Vía Libre pilot. Each needs its own change.
- No GUIDO level, maturity grade or savings claim is made or supported.
