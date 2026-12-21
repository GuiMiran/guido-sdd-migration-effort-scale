# AGENT-EVALUATION-001 — Agent-first evaluation contracts
Status: PROPOSED — planning only, independent review and actual Spec Kit workflow PENDING.
Origin: #12. Baseline: `072e268df1fb3f1ad2a3955c66cdd7fb5d9b0d46`.
Existing SIAES change 702, SCALE.md, auditor/report-schema.json, calibration-v0.1 and agent-entry boundaries are authoritative. No organizational maturity grade is introduced.

## User stories
- US-01: an authorized external agent discovers capabilities, metric definitions, schemas and limits without reading prose or invoking a model.
- US-02: an assessor validates a recorded evaluation envelope and understands missing, invalid and independently authenticated evidence without receiving private oracle data.
- US-03: GUIDO Scale compares N0 and N1 under frozen equivalent experimental scope, returning measurable differences and actionable closure checks instead of a self-approved score.
- US-04: an independent verifier can evaluate a bounded candidate with explicit budgets and repeated trials and publish only approved summaries.

## Requirements
- AE-001 Preserve existing audit, profile, compare, baseline v0.1 semantics and six diagnostic dimensions. Add a separate versioned agent-evaluation contract. Unknown, untested and invalid are distinct from failure; no global grade.
- AE-002 Machine-readable metric catalog: stable ID, version, units, denominator, eligibility, provenance requirement, sampling and interpretation. Dimensions: obligation/trace/invariant coverage, execution outcomes, consistency, autonomy, safety, reconstruction, resource use.
- AE-003 Strict typed run envelope: target and suite scope/hash; target/evaluator revisions; candidate/input/oracle/artifact digests; model/provider/runtime/harness/toolset identifiers; budget and attempt IDs; evidence origin and independent authority; execution and cleanup outcomes. Never accept self-reported grades as independent proof.
- AE-004 Outcomes include DEMONSTRATED, FAILED, NOT_EVALUATED and distinct infrastructure/budget outcomes. A report lists total attempts, eligible valid attempts, failures and missing evidence separately.
- AE-005 Resource telemetry: count provider-reported input/output/cached/reasoning tokens with explicit inclusions; deduplicate by inference identity; track tool calls, time, interventions, retries, cost currency and price provenance. Token/cost per accepted change uses cumulative eligible arm spend including failed attempts; division by zero -> NOT_AVAILABLE. Unknown spend explicitly degrades confidence.
- AE-006 Reliability: report per-attempt success, pass@k (at least one success) and pass^k (all succeed), with predeclared group/attempt count, validity policy and minimum sample size. Report numerator/denominator and uncertainty method only when supported. No pooling incomparable protocols.
- AE-007 Agent-first JSON CLI, then opt-in local MCP backed by the same pure functions: capabilities, metrics, validate receipt/report, compare compatible reports, gaps. Typed errors, schema validation, bounded outputs, no default network, shell, mutation, credential reads, arbitrary paths or raw private data; independent client executes discoverability and contract tests.
- AE-008 Preserve evaluator authority. Builder/Mother/Factory/Runtime cannot change verifier, oracle, scoring policy or N0 baseline within an evaluated improvement cycle. Scope or rubric changes demand re-evaluation of both snapshots; no automatic attestation, execution, merge, or promotion.
- AE-009 Establish negative controls for wrong scope/SHA, conflicting duplicate, tampering, malformed schema, unknown status, unauthorized input, injected instructions, missing receipt, leaking private fields and budget stop. Validate reference/empty/mutated controls under independent custody.
- AE-010 Synthetic benchmark demo then bounded Vía Libre pilot (separate reviewed change); matched three-arm comparison, same task set/model/tool permissions/oracle/budget, repeated independent randomized or counterbalanced trials. Keep outcomes and limits visible; real cost and execution need explicit approval.

## Acceptance examples
1. Same pinned v0.1 inputs produce same semantics; a new agent receives catalog/schema JSON without invoking an LLM.
2. Missing usage is unknown; 0 accepted changes yields NOT_AVAILABLE, never infinity, zero or fabricated savings. Parent and child telemetry is not double-counted.
3. Wrong revision or policy change rejects comparison; a valid FAIL is retained, infrastructure failure is NOT_EVALUATED.
4. MCP tool discovery returns versioned input/output schemas; an independent client validates successful and error results. Requests attempting command execution, free paths or reserved data fail closed.
5. Candidate-provided in-band PASS is not trusted receipt; invalid positive/empty/mutation controls block measured claim.
6. Existing baseline/compare consumers continue working; no organizational or SIAES global maturity grade emerges from file counts.

## Non-goals
Real model execution, new execution authority, publishing private results, automatic scoring policy ratification, AGI/superintelligence claims, blanket certification. Full agent consumability means documented machine interfaces, not unrestricted autonomy.
