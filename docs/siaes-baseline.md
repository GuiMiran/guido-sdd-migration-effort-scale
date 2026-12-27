# SIAES baseline and comparison

SIAES uses GUIDO as an evaluator outside the write authority of the system being improved.

## N=0 contract

Freeze the target repository and record its full commit SHA. Freeze the GUIDO evaluator and record its full commit SHA. Assess one named scope using one named rubric and protocol. Every GUIDO v0.1 dimension must be present. Missing substantive review is `NOT_ASSESSED`; reconstruction that has not been validly executed is `NOT_TESTED`.

The baseline deliberately has no aggregate score or maturity level. File presence is evidence inventory, not proof of quality.

### Rules enforced (change 705)

A baseline is rejected when `target.repository` or `evaluator.repository` is missing or not `owner/name`, when a `score`, `level` or `confidence_percentage` key appears anywhere, when a dimension is `OBSERVED` without evidence, when evidence or limitations are not lists of text, or when `claim_boundary` is empty. These rules were already required by change 702; change 705 made the code enforce them.

## N=0 → N=1

Compare only assessments with the same target repository, evaluator repository and revision, scope, rubric and protocol:

```sh
guido compare baseline-n0.json baseline-n1.json
```

A changed evaluator or protocol is incompatible. Re-evaluate both snapshots under the same evaluator before comparison.

## Authority boundary

During an active improvement cycle, Mother Agent, Agent Factory and Autonomous Runtime have no write authority over:
- the evaluator implementation or rubric;
- the frozen baseline;
- the acceptance rule;
- reserved reconstruction/oracle tests.

They may propose changes through a separate governed change after the experiment. Such a change cannot retroactively improve the active result.

GUIDO output is diagnostic evidence. It is not certification and is not proof of AGI, superintelligence or general agent capability.

## First target

The first SIAES target is a pinned revision of `GuiMiran/spectra`. After this change is independently verified, capture Spectra N=0 and only then allow Mother Agent v0.1 to propose an improvement plan.
