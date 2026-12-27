# Quickstart — assemble the packet and review

```sh
P=/tmp/packet-707; mkdir -p $P/target $P/policy
S=707be422acd8413bbb2f3f9e58f10238a4a2d145; E=95adda7760e11d6ed4627effc0677f6c13fd1acd
git clone -q https://github.com/GuiMiran/spectra /tmp/spectra && cd /tmp/spectra
for f in $(git ls-tree --name-only $S docs/ejemplos/tesoreria/specs/); do git show $S:$f > $P/target/$(basename $f); done
cd <this repository>
git show $E:SCALE.md > $P/policy/SCALE.md
git show $E:docs/calibration-v0.1.md > $P/policy/calibration-v0.1.md
git show $E:auditor/report-schema.json > $P/policy/report-schema.json
git show $E:auditor/prompts/review.md > $P/policy/review.md
cp specs/707-tesoreria-two-agent-review/inventory.md $P/inventory.md
cp specs/707-tesoreria-two-agent-review/contracts/reviewer-instructions.md $P/INSTRUCTIONS.md
(cd $P && sha256sum $(find . -type f | sort))   # must match baselines/spectra/tesoreria-n0/packet-manifest.json
```

Reviewer B (Codex): open a session with `/tmp/packet-707` as its only workspace, give it `INSTRUCTIONS.md`, save its JSON as `reviewer-b.json`. See [data-model.md](data-model.md) for reconciliation.
