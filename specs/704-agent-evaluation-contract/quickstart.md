# Quickstart — validate change 704

Prerequisites: a checkout of this branch and Python ≥ 3.10.

```sh
python -m pip install -r requirements-ci.txt
PYTHONPATH=src python -m unittest discover -s tests -v
python scripts/verify_repository.py
PYTHONPATH=src python -m guido_auditor.cli agent-eval catalog
PYTHONPATH=src python -m guido_auditor.cli agent-eval validate examples/agent-eval/rc-3-of-4.json
PYTHONPATH=src python -m guido_auditor.cli agent-eval compare examples/agent-eval/arm-no-extra-harness.json examples/agent-eval/arm-sdd-only.json examples/agent-eval/arm-governed-harness.json
```

Expected:
- All tests pass, including the v0.1 suites.
- `rc-3-of-4.json` reports `planned_slot_coverage@1` = 3/4 (0.75), `unknown` = 1, posture PENDING.
- The three-arm comparison lists each arm without a ranking or total.
- `compare` with `arm-model-changed.json` exits 2 with `NOT_COMPARABLE: frozen_controls.model`.

Fixture-by-case mapping is in [tasks.md](tasks.md), tasks T010–T018; field rules are in [data-model.md](data-model.md).
