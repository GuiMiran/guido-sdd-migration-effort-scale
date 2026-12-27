# SDD repository evidence audit

Repository: `/tmp/spectra-n0`
Commit: `707be422acd8413bbb2f3f9e58f10238a4a2d145`

Observed: 7/8; no evidence: 1/8.

| Dimension | Check | Status | Evidence |
|---|---|---|---|
| documentation | Project README | observed | `README.md` |
| documentation | Versioned specifications | observed | `.spectra/prompt-evolution/state.json`, `docs/ejemplos/contabilidad/specs/00-index.md`, `docs/ejemplos/contabilidad/specs/01-glosario.md` |
| governance | Contribution guidance | observed | `CONTRIBUTING.md`, `test/fixtures/harness-audits/agent-fail/CONTRIBUTING.md`, `test/fixtures/harness-audits/agent-pass/CONTRIBUTING.md` |
| governance | Security policy | no_evidence | — |
| automation | CI workflow | observed | `.github/workflows/a1-recorded-integration.yml`, `.github/workflows/ecosystem-observe.yml`, `.github/workflows/external-runtime-evaluation.yml` |
| quality | Versioned tests | observed | `test/a1-contracts.test.js`, `test/a1-projection.test.js`, `test/agent-farm-web.test.js` |
| agents | Agent instructions or contract | observed | `AGENTS.md`, `.claude/agents/spectra-adopter.md`, `.claude/agents/spectra-auditor.md` |
| traceability | Explicit trace mapping | observed | `docs/architecture/decisions/0024-trace-source-roots.md`, `docs/ecosystem/traceability.md`, `docs/ejemplos/contabilidad/specs/12-trace.md` |

## Next steps

- Document security reporting in SECURITY.md.

## Interpretation

Repository file presence only; observed does not imply quality or enforcement.
Absence means the check found no matching file, not that the practice does not exist.
No organizational GUIDO level or migration effort is assigned by this scan.
