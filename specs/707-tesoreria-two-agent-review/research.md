# Research — Change 707

## R1 Reviewer independence
- **Decision**: reviewer A = fresh Claude agent (Sonnet) launched with only the packet path and instructions; reviewer B = OpenAI Codex run by the owner.
- **Rationale**: owner decision (Clarifications). Two providers reduce correlated errors. This session holds no OpenAI credentials and must not request them.
- **Alternatives**: two Claude agents on different models (rejected by the owner's choice; same-provider correlation).

## R2 Packet transport
- **Decision**: manifest with SHA-256 per file; assemble with `git show <rev>:<path>` from the two pinned revisions.
- **Rationale**: copying the files would break repository Markdown link checks and duplicate SPECTRA content. A manifest is enough to prove both reviewers saw identical bytes.

## R3 Reconciliation rules
Fixed in spec.md (User Story 2 and Edge Cases) before any report is read. Restated in data-model.md so the test can apply them mechanically.

## R4 Obligation outcome semantics
- **Decision**: the Tesorería scope has no implementation, so obligation `basis` is `EXISTING_IMPLEMENTATION` only if reviewers find one; otherwise outcomes are expected to be `NOT_EVALUATED`. The question the inventory answers for specs is Spec Coverage (which obligations are stated), recorded in the dimension rationale and findings.
- **Rationale**: the report schema's outcome is behavioural; a documentation review cannot demonstrate behaviour.
