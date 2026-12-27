# Data model — siaes-baseline/0.1 rules after change 705

Existing fields are unchanged; this lists the rules enforced.

## Baseline

| Field | Rule | Source |
|---|---|---|
| `schema_version` | `siaes-baseline/0.1` | 702 (unchanged) |
| `target.repository` | required, `owner/name` | D3 · BASE-001 |
| `target.revision` | full 40-hex SHA | 702 (unchanged) |
| `evaluator.repository` | required, `owner/name` | D3 · BASE-002 |
| `evaluator.revision` | full 40-hex SHA | 702 (unchanged) |
| `assessment.scope`, `.rubric`, `.protocol` | required, non-empty | 702 (unchanged) |
| `observations` | exactly the six dimensions | 702 (unchanged) |
| `claim_boundary` | required, non-empty text | D7 · CLAIM-001 |
| any object key `score`, `level`, `confidence_percentage` (any case, any depth) | rejected | D2 · BASE-004 |

## Observation

| Field | Rule | Source |
|---|---|---|
| `status` | OBSERVED, NOT_ASSESSED, NOT_TESTED, FAILED | 702 (unchanged) |
| `evidence` | list of text; at least one item when status is OBSERVED | D5, D6 · BASE-005 |
| `limitations` | list of text when present | D6 · BASE-005 |

## Comparison compatibility

Rejected, naming every difference, when any of these differ: `assessment.scope`, `assessment.rubric`, `assessment.protocol`, `evaluator.revision` (702), `target.repository` (D1 · CMP-001), `evaluator.repository` (D4 · GOV-002).
