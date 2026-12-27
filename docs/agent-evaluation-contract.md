# Agent evaluation contract — guido-agent-eval/1.0

Status: PROPOSED (change 704). Independent review pending; not ratified. This contract does not change GUIDO v0.1 diagnostics, the SIAES baseline or organizational scoring.

## What it is

A read-only, versioned contract that lets an agent or assessor check an evaluation record without prose, a model or the network.

- Catalog: [auditor/agent-eval-1.0.catalog.json](../auditor/agent-eval-1.0.catalog.json): outcomes, dimensions, metrics, bounds, posture rules, pilot arms and the proposed v0.1 mapping.
- Record schema: [auditor/agent-eval-1.0.schema.json](../auditor/agent-eval-1.0.schema.json) (structure only).
- Semantic rules and summary: [src/guido_auditor/agent_eval.py](../src/guido_auditor/agent_eval.py).
- Synthetic fixtures: [examples/agent-eval/](../examples/agent-eval/).

```sh
PYTHONPATH=src python -m guido_auditor.cli agent-eval catalog
PYTHONPATH=src python -m guido_auditor.cli agent-eval validate examples/agent-eval/rc-3-of-4.json
PYTHONPATH=src python -m guido_auditor.cli agent-eval compare examples/agent-eval/arm-no-extra-harness.json examples/agent-eval/arm-sdd-only.json examples/agent-eval/arm-governed-harness.json
```

Exit code 0 means accepted, 2 means rejected; the rejection code is printed on stderr.

## Rules that matter

- **Five outcomes**: DEMONSTRATED, FAILED, NOT_EVALUATED, INFRA_ERROR, BUDGET_STOP. Only FAILED is a functional failure. Invalid input is rejected, not counted.
- **Coverage is over planned slots**: `planned_slot_coverage@1` divides by every planned slot and reports unknown slots. Three receipts for four planned slots is 3/4 = 75 %, never 100 %. The conditional `evaluated_slot_success_rate@1` is labelled "evaluated-only, not coverage".
- **No compensation**: six dimensions are reported side by side. A critical violation in security or governed autonomy blocks the posture, whatever the cost or other results.
- **Nothing is authenticated**: receipts are recorded only. A receipt that claims authentication or independent authority is rejected.
- **Matched arms only**: NO_EXTRA_HARNESS, SDD_ONLY and GOVERNED_HARNESS share task set, model, toolset, permissions, rubric, oracle, budget and safety policy; any difference rejects the comparison.
- **Posture grants nothing**: ELIGIBLE_FOR_INDEPENDENT_REVIEW is the best value; there is no "promoted".

## Proposed mapping to v0.1 (for owner review)

| 1.0 outcome | v0.1 status |
|---|---|
| DEMONSTRATED | OBSERVED |
| FAILED | FAILED |
| NOT_EVALUATED, INFRA_ERROR, BUDGET_STOP | NOT_TESTED |
| — | NOT_ASSESSED (no assessment attempted) |

## Not in this contract

MCP adapter, private verifier, authenticated receipts, real or live pilot runs, provider spend and any maturity grade. Each needs its own reviewed change.
