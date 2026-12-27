# Research — Change 704

No `NEEDS CLARIFICATION` remained in the Technical Context. Each decision below records what was chosen and why.

## R1 Validation without a runtime dependency
- **Decision**: hand-written stdlib validation in `agent_eval.py`, plus a published JSON Schema that tests check against with the already-pinned `jsonschema` (CI only).
- **Rationale**: FR-017 forbids new dependencies; the CLI must work from a bare install. Semantic rules (duplicates, coverage, posture, authority claims) cannot be expressed in JSON Schema anyway.
- **Alternatives**: making `jsonschema` a runtime dependency (rejected, FR-017); schema only (rejected, cannot enforce semantics).

## R2 Coverage definition (704-RC)
- **Decision**: metric `planned_slot_coverage@1` = slots with at least one DEMONSTRATED receipt ÷ all planned slots, reported with `unknown_slots` (planned slots with no receipt). Optional `evaluated_slot_success_rate@1` = demonstrated slots ÷ slots with at least one receipt, explicitly labelled conditional.
- **Rationale**: the unaccepted prototype divided by evaluated slots and showed 3/3 = 100 % with one slot missing. Fixing the denominator to planned slots makes that impossible.
- **Alternatives**: dropping the conditional rate (kept, because issue #14 allows it if labelled; a separate name prevents confusion).

## R3 Posture instead of a score
- **Decision**: posture ∈ {BLOCKED, PENDING, ELIGIBLE_FOR_INDEPENDENT_REVIEW}. BLOCKED if any receipt marks a critical violation in security or governed autonomy. PENDING if any required dimension lacks evidence, any planned slot is unknown, coverage < 1, or usage telemetry is incomplete. Otherwise eligible for review.
- **Rationale**: 704-02 forbids compensation; AGENTS.md forbids grades. "Eligible for review" grants nothing.
- **Alternatives**: weighted scalar (rejected, F2); a PROMOTED value (rejected, no authority).

## R4 Forged authority
- **Decision**: `evidence.origin` ∈ {SELF_REPORTED, RECORDED_BY_RUNTIME}; `evidence.authenticated` must be `false` in contract 1.0. A self-reported receipt that claims `RECORDED_BY_RUNTIME` with `authority: independent`, or any `authenticated: true`, is rejected.
- **Rationale**: FR-010; there is no independent authority yet, so no receipt can be authenticated by this contract.

## R5 Comparison compatibility
- **Decision**: frozen controls = task_set, model, toolset, permissions, rubric, oracle, budget, safety_policy (each a string identity or digest). Comparison requires identical frozen controls, contract version and protocol, and distinct arms from the allowed three.
- **Rationale**: 704-04. Mirrors the existing v0.1 `compare` refusal style.

## R6 Telemetry
- **Decision**: usage fields (input_tokens, output_tokens, cost) are optional integers ≥ 0; absent means UNKNOWN. Totals are reported as `{value, complete}`; incomplete totals set posture to at most PENDING.
- **Rationale**: AE-005 of 703; "missing is never zero".

## R7 Spec Kit provenance
- **Decision**: Spec Kit 1.4.8, installed with `uv tool install` from `git+https://github.com/github/spec-kit.git@4ffb98d96e958f51492544e31a6edeee2f029cfd`, initialised with `specify init --here --force --non-interactive --integration claude`. Skills invoked through the Claude Code session: speckit-specify, speckit-clarify, speckit-plan, speckit-tasks, speckit-analyze. The `.specify/` and `.claude/skills/` folders are not committed in this change.
- **Limitation**: the GitHub API was not reachable from this session for the spec-kit repository, so the tag-to-commit mapping of v1.4.8 was not cross-checked; the commit hash itself pins the source.
