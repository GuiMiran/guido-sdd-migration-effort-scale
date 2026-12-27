# Quickstart — validate change 705

```sh
python -m pip install -r requirements-ci.txt
PYTHONPATH=src python -m unittest discover -s tests -v
python scripts/verify_repository.py
```

Expected: all tests pass, including the seven `test_d*` regressions in `tests/test_baseline.py`, the original six baseline tests and the 704 v0.1 regression. Rules are listed in [data-model.md](data-model.md).
