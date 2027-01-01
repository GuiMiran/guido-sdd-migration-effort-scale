# Data model — Change 707

## Packet manifest (`packet-manifest.json`)
`{ "protocol": "calibration-v0.1/two-agent-blind-v1", "files": [ { "source": "GuiMiran/spectra" | "GuiMiran/guido-sdd-migration-effort-scale" | "inventory", "revision": <40-hex or null>, "path": <packet path>, "sha256": <hex> } ] }`

## Reviewer report
Exactly `auditor/report-schema.json`; `revision` = `707be422acd8413bbb2f3f9e58f10238a4a2d145`; `rubric` = `guido-scale-v0.1`.

## Run record (`reviews/runs.json`)
Per reviewer: `reviewer` (A/B), `provider`, `model` (as reported), `date`, `attempts`, `sha256` of the stored report, `valid` (schema).

## Reconciliation (mechanical)
| Input A | Input B | Reconciled |
|---|---|---|
| dimension OBSERVED with all cited evidence in packet | same | OBSERVED, both rationales |
| any other pair | | NOT_ASSESSED, both statuses and rationales |
| reconstructability, any | any | NOT_TESTED |
| obligation outcome equal | equal | that outcome |
| obligation outcome different | | NOT_EVALUATED, both kept |
| report invalid after one retry | | that reviewer's decisions treated as NOT_ASSESSED / NOT_EVALUATED |

Agreement: `matching / comparable` for 14 obligations and 6 dimensions; a decision is comparable when both reviewers produced a valid value for it.

## Reviewed baseline (`baseline-n0.json`)
`siaes-baseline/0.1`; scope `spectra-tesoreria-specs-v1`; rubric `GUIDO-v0.1`; protocol `calibration-v0.1/two-agent-blind-v1`; observations from the reconciliation (dimension names mapped specCoverage → spec_coverage, etc.); `independence` lists both reviewers and limits; `reviews` lists report digests.
