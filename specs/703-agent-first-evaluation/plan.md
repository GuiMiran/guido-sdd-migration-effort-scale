# Plan — Change 703
Planning proposal only; no implementation until supported Spec Kit specify/clarify/plan/tasks/analyze and independent review. Current repository .claude contains harness commands, no registered Spec Kit integration observed; provision pinned supported integration separately if needed.

## Research & design decisions (2026-12-21)
- [SWE-bench Pro V2](https://labs.scale.com/leaderboard/swe_bench_pro_public_v2) and [contamination analysis](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/): pristine regrading and reference/empty negative controls; rotate heldouts.
- [MirrorCode](https://epoch.ai/benchmarks/mirrorcode): source-blind reconstruction and longer-horizon tasks; benchmark results are not directly transferable to our projects.
- [Inspect AI](https://inspect.aisi.org.uk/running.html): bounded evaluation lifecycle and resumable handling; adapter compatibility is a future decision, not a dependency.
- [Anthropic agent evals](https://www.anthropic.com/research/demystifying-evals-for-ai-agents): distinguish success from consistency.
- [AgentDojo](https://github.com/ethz-spylab/agentdojo): tool/data adversarial controls.
- [OpenTelemetry GenAI](https://opentelemetry.io/docs/specs/semconv/registry/attributes/gen-ai/): usage normalization; pin convention version and deduplicate, avoid raw trace content.
- [MCP tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools): versioned schemas/structured results, negotiate supported version; annotations are not authorization.
- [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1): risk lens, not formal compliance claim.

## Phases & authority
1. Confirm baseline and dependencies; owner ratifies metric semantics *separately* from organizational scoring. Preserve 702 and v0.1.
2. Pure deterministic catalog + envelope schemas, validation and comparison; version negotiation, tests and fixture-based examples. Plan proposed locations src/guido_auditor/, auditor/, tests/, docs/; confirm after Spec Kit.
3. Document CLI JSON commands, discover catalog, validate and compare; never automatically run evaluated repository or arbitrary user paths.
4. Separate reviewed MCP adapter change if transport/security policy changes. Use pinned SDK or supported protocol per review; independent client positive/negative controls. Local opt-in, no server deployment.
5. Companion private registry under authorized verifier; only public schema/aggregate projection shared. Runtime remains the executor; SPECTRA owns task/trace/proposal semantics, Scale owns metrics. Follow https://github.com/GuiMiran/spectra/issues/75.
6. Vía Libre synthetic pilot then real matched trial under approved scope, frozen oracle, repeat count, budgets, candidate identity and review. Report counts/uncertainty and non-comparability explicitly. Review no cross-arm oracle contamination.
7. Update changelog/navigation/security policy and cross-repo pinned evidence. Enforce required checks separately with owner approval; current Scale ruleset list empty.

## Risks
Benchmark contamination, proxy/tampered telemetry, inflated score, cumulative spend, candidate access to oracle, scale drift, incompatible comparison, untrusted prompt content. Mitigation: sealed oracle, immutable receipts, controlled runtime, fail closed, no raw private content and separation of roles.

## Review and rollback
Preserve v0.1 CLI and existing baseline files; opt-in new contract version. Revert only new artifacts if unaccepted; no rewriting historic results. No code change, release, merge, scoring decision or capability escalation in planning PR.
