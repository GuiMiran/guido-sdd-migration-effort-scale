# Changelog

## Unreleased

### Added — change 706 (SPECTRA baseline N=0)

- `baselines/spectra/n0/`: first pinned SIAES N=0 for SPECTRA @ 707be422,
  evaluator @ 95adda77. Five dimensions NOT_ASSESSED, reconstructability
  NOT_TESTED, with the missing evidence named per dimension. The guido audit
  inventory is stored unchanged and reproduced byte-for-byte twice.
- No evaluator code change.

### Fixed — change 705 (revalidation of change 702)

- `guido compare` now rejects baselines of different target or evaluator
  repositories. Validation rejects nested score, level or confidence keys,
  missing repository identities, OBSERVED without evidence, non-text
  limitations and an empty claim boundary. Rules come from 702; schema
  `siaes-baseline/0.1` is unchanged.
- Discloses that PR #11 merged with INV-SDD-001 failing; its history and
  the 702 specification files are not edited.

### Added — change 704 (agent evaluation contract 1.0, proposed)

- `guido agent-eval catalog | validate | compare`: read-only, stdlib-only
  contract `guido-agent-eval/1.0` with schema, metric catalog and labelled
  synthetic fixtures. See docs/agent-evaluation-contract.md.
- Planned-slot coverage over all planned slots (704-RC): 3 of 4 planned slots
  is 75 % with 1 unknown, never 100 %.
- Five outcomes, non-compensating posture over six dimensions, fail-closed
  parsing and rejection of duplicate, forged or non-comparable records.

### Boundaries — change 704

- v0.1 audit, profile, baseline schema and `guido compare` are unchanged.
- No MCP server, no real execution, no receipt authentication, no grade.
- Supersedes draft PR #15; its history is preserved.

- Add root AGENTS entry and bidirectional navigation to SPECTRA's shared
  governance hub; keep assessment ownership and execution boundaries local.

### Added

- Proposed `GUIDO Verify` GitHub Actions workflow for PRs targeting main, pushes
  to main and manual dispatch; read-only permissions, pinned actions and bounded
  runtime.
- Repository verifier: strict JSON syntax, diagnostic report/schema validation
  and local inline Markdown target checks. Remote schema references are rejected.
- Negative tests for invalid reports, authority escalation, malformed JSON,
  duplicate keys, missing examples and broken/unsafe document targets.
- Local verification instructions and the separate required-check setup.
- English, specification-format-agnostic guide for target repository evaluation,
  separating inventory, qualitative review and isolated reconstruction.
- Didactic README with an evaluation flowchart, instrument selection and
  evidence-to-claim examples; no new scoring policy.

### Boundaries

- No GUIDO score, attestation, CLI output or report-schema change.
- A workflow file does not establish enforced main protection; administrator
  configuration and verification of effective rules remain separate.
