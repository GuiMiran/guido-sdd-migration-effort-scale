# Data model — baseline N=0

Follows `siaes-baseline/0.1` as enforced after change 705 (see `src/guido_auditor/baseline.py` and `docs/siaes-baseline.md`).

| Field | N=0 value |
|---|---|
| `target` | `GuiMiran/spectra` @ `707be422acd8413bbb2f3f9e58f10238a4a2d145` |
| `evaluator` | `GuiMiran/guido-sdd-migration-effort-scale` @ `95adda7760e11d6ed4627effc0677f6c13fd1acd` |
| `assessment.scope` | `spectra-specification-product-v1` (paths in research.md R3) |
| `assessment.rubric` / `.protocol` | `GUIDO-v0.1` / `calibration-v0.1` |
| `observations.*` | NOT_ASSESSED ×5, NOT_TESTED ×1; evidence = inventory reference; limitations name the missing basis |
| `claim_boundary` | diagnostic only, no grade |
| `inventory` | path, command and SHA-256 of `audit.json` and `audit.md` (extra field, allowed by 0.1) |
| `independence` | reviewer count 1, not independent (extra field) |

Negative controls (test only, not stored): change one of `evaluator.revision`, `assessment.rubric`, `assessment.protocol`, `assessment.scope`, `target.repository`.
