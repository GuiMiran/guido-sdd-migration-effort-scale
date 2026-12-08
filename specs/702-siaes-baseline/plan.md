# Plan — SIAES-BASELINE-001

1. Extend the diagnostic model with a machine-readable baseline envelope that records target/evaluator revisions, scope, rubric/protocol identifiers, six observations, evidence and limitations.
2. Add deterministic baseline validation/serialization without changing inventory scoring semantics.
3. Add a `guido compare` path that checks compatibility before producing a diagnostic delta.
4. Add unit tests for reproducibility semantics, unknown/not-tested handling, incompatible comparisons and evidence preservation.
5. Document the SIAES evaluator authority boundary and first Spectra N=0 workflow.
6. Run unit tests and repository verification; record results in evidence.md in the implementation commit.

No maturity score or GUIDO organizational level is introduced by this change.
