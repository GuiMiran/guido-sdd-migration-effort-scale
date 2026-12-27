# Quickstart — reproduce N=0

```sh
git clone https://github.com/GuiMiran/spectra /tmp/spectra-n0
git -C /tmp/spectra-n0 checkout 707be422acd8413bbb2f3f9e58f10238a4a2d145
git worktree add /tmp/eval-95adda7 95adda7760e11d6ed4627effc0677f6c13fd1acd   # pinned evaluator
(cd /tmp/eval-95adda7 && PYTHONPATH=src python -m guido_auditor.cli audit /tmp/spectra-n0 --output-dir /tmp/n0-out)
sha256sum /tmp/n0-out/audit.json /tmp/n0-out/audit.md
# from this branch:
PYTHONPATH=src python -m guido_auditor.cli compare baselines/spectra/n0/baseline-n0.json baselines/spectra/n0/baseline-n0.json
```

Expected: digests equal those in `baselines/spectra/n0/baseline-n0.json` under `inventory`; compare reports `compatible: true` and `changes: {}`. Values are in [data-model.md](data-model.md).
