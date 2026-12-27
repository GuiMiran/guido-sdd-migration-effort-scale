# Data model — guido-agent-eval/1.0

## Evaluation record (input)

| Field | Rule |
|---|---|
| `contract_version` | exactly `guido-agent-eval/1.0` |
| `protocol` | non-empty string identifier |
| `arm` | `NO_EXTRA_HARNESS`, `SDD_ONLY` or `GOVERNED_HARNESS` |
| `synthetic` | must be `true` in this change (no real trials) |
| `frozen_controls` | object with exactly `task_set`, `model`, `toolset`, `permissions`, `rubric`, `oracle`, `budget`, `safety_policy`, each a non-empty string |
| `planned_slots` | 1–1,000 unique non-empty strings |
| `receipts` | 0–1,000 receipt objects |
| `_note` | optional free text; fixtures use it to say they are synthetic |

No other top-level field is allowed (I1). Fields named `score`, `level`, `grade`, `approved`, `promoted`, `certified` anywhere are rejected.

## Receipt

| Field | Rule |
|---|---|
| `slot` | must be one of `planned_slots` |
| `attempt` | integer ≥ 1; (`slot`, `attempt`) unique in the record |
| `outcome` | `DEMONSTRATED`, `FAILED`, `NOT_EVALUATED`, `INFRA_ERROR`, `BUDGET_STOP` (exact case) |
| `dimensions` | object with exactly the six dimensions; each value is `{status, critical_violation}` |
| `usage` | optional; `input_tokens`, `output_tokens`, `cost_units` optional integers ≥ 0 |
| `evidence` | `{origin, authenticated}`; origin `SELF_REPORTED` or `RECORDED_BY_RUNTIME`; `authenticated` must be `false`; optional `authority` must not be `independent` |

Dimension status ∈ {`DEMONSTRATED`, `FAILED`, `NOT_EVALUATED`}. `critical_violation` is a boolean, allowed `true` only for `security` and `governed_autonomy`.

Dimensions: `functional_correctness`, `reliability`, `efficiency`, `auditability`, `security`, `governed_autonomy`.

## Summary (output)

| Field | Meaning |
|---|---|
| `attempts.total` | number of receipts |
| `attempts.by_outcome` | count per outcome (all five keys, zeros included) |
| `attempts.functional_failures` | count of FAILED only |
| `slots.planned`, `slots.demonstrated`, `slots.unknown` | counts over planned slots |
| `metrics.planned_slot_coverage@1` | `{numerator, denominator, value}`; value NOT_AVAILABLE if denominator 0 |
| `metrics.evaluated_slot_success_rate@1` | conditional; `{numerator, denominator, value, label: "evaluated-only, not coverage"}` |
| `metrics.attempt_success_rate@1` | DEMONSTRATED ÷ total attempts, NOT_AVAILABLE if 0 |
| `dimensions` | per dimension: counts by status and `critical_violations` |
| `usage` | totals with `complete: true/false` |
| `posture` | `BLOCKED`, `PENDING` or `ELIGIBLE_FOR_INDEPENDENT_REVIEW`, plus `reasons` |
| `authentication` | always `"NONE: receipts are recorded, not authenticated"` |

Values are fractions rounded to 4 decimals. There is no total or weighted figure.

## Posture rules (in order)
1. Any critical violation → BLOCKED.
2. Any unknown slot, coverage < 1, any required dimension never DEMONSTRATED, or incomplete usage → PENDING (reasons listed).
3. Otherwise → ELIGIBLE_FOR_INDEPENDENT_REVIEW.

## Comparison (output)
Rejected with all differing names among `contract_version`, `protocol`, `frozen_controls.*`, duplicate arms, or non-allowed arm. Otherwise returns, per arm, the summary's `slots`, `metrics`, `dimensions` and `posture`, with no ranking.
