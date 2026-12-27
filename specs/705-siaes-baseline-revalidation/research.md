# Research — Change 705

## R1 Tighten in place or bump the schema
- **Decision**: tighten in place, keep `siaes-baseline/0.1`.
- **Rationale**: the rules come from 702's own requirements; the code under-enforced them. No stored baseline exists (repository search on 2026-12-27 found `siaes-baseline/0.1` only in code and tests), so nothing published becomes invalid.
- **Alternatives**: `siaes-baseline/0.2` (rejected: implies new semantics and would leave 0.1 permanently lax).

## R2 Where grade keys are searched
- **Decision**: recursive search of object keys only, case-insensitive, for `score`, `level`, `confidence_percentage`.
- **Rationale**: BASE-004 bans guessed grades anywhere; free text in evidence or limitations may mention the words legitimately.

## R3 Repository identity format
- **Decision**: `owner/name`, one slash, both parts non-empty, no spaces.
- **Rationale**: matches GitHub identities already used in the sample and docs.

## R4 Reproduction (2026-12-27, main `913af1d`)
Each defect was demonstrated with the existing test `sample()` helper: D1 compare of a different target repository ACCEPTED; D2 nested `score` ACCEPTED; D3 missing `target.repository` ACCEPTED; D4 different evaluator repository with the same SHA ACCEPTED; D5 OBSERVED with empty evidence ACCEPTED; D6 `limitations: 5` ACCEPTED; D7 empty `claim_boundary` ACCEPTED. Control: `evidence: "x"` was already rejected.

## R5 #11 failure
`python3 -I .github/sdd/check_change.py 9afaf3af43228d2adc7e6d26f956eaee1050f929 <#11 head 7ebdbcb>` → `INV-SDD-001: missing regular specs/702-siaes-baseline/plan.md`. First commit `04d51e9` contains spec.md only.
