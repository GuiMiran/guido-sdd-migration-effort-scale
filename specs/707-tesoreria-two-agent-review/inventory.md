# Obligation inventory — Tesorería scope (frozen)

**Status**: APPROVED by the owner, Guido Miranda, in the Claude session on 2026-12-27 ("Si"), before any reviewer saw it.
**Scope**: `GuiMiran/spectra` @ `707be422acd8413bbb2f3f9e58f10238a4a2d145`, folder `docs/ejemplos/tesoreria/specs/`.
**Selection method**: obligations a treasury module for Spanish SMEs must meet, derived from the domain and not from the specification text, so that coverage can be measured against the specification. Drafted by the builder; authority comes from the owner's approval.
**Denominator**: 14 obligations, 12 mandatory.

| ID | Obligation | Mandatory | Note |
|---|---|---|---|
| O-01 | Validate IBAN (ISO 13616, mod-97) | yes | |
| O-02 | Import an AEB Norma 43 statement with balance control | yes | |
| O-03 | Import an ISO 20022 camt.053 statement | no | |
| O-04 | Re-importing a statement does not duplicate movements | yes | |
| O-05 | Reconciled amount never exceeds the movement or the invoice outstanding | yes | |
| O-06 | Undoing a reconciliation leaves the invoice exactly as before | yes | |
| O-07 | A SEPA direct debit requires a valid mandate: reference, creditor identifier, signature date | yes | |
| O-08 | Debtor pre-notification before collection (14 days unless agreed) | yes | ⚠ legal term not verified against the official rulebook |
| O-09 | Direct-debit sequence types | no | ⚠ may be simplified in the current SEPA rulebook; not verified |
| O-10 | A returned debit reopens the invoice and records the reason | yes | |
| O-11 | Generate an ISO 20022 pain.001 payment order without sending it to the bank | yes | |
| O-12 | A closed period does not change without a recorded reopening | yes | |
| O-13 | Without permission, balances and movements are not visible | yes | |
| O-14 | Audit trail of import, reconcile, undo and approve | yes | |

Reviewers must treat ⚠ items as unverified law: they may judge whether the specification states the obligation, not whether the legal term is correct.
