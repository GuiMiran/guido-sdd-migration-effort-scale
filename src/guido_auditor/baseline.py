"""SIAES diagnostic baseline envelope and compatibility-aware comparison."""

import json
from pathlib import Path

DIMENSIONS = (
    "spec_coverage", "spec_quality", "traceability",
    "invariant_coverage", "domain_extraction", "reconstructability",
)
STATUSES = {"OBSERVED", "NOT_ASSESSED", "NOT_TESTED", "FAILED"}


def validate(report):
    if report.get("schema_version") != "siaes-baseline/0.1":
        raise ValueError("Unsupported baseline schema")
    for section in ("target", "evaluator", "assessment"):
        if not isinstance(report.get(section), dict):
            raise ValueError(f"Missing {section}")
    for section in ("target", "evaluator"):
        revision = report[section].get("revision", "")
        if len(revision) != 40 or any(c not in "0123456789abcdefABCDEF" for c in revision):
            raise ValueError(f"{section}.revision must be a full 40-character commit SHA")
    assessment = report["assessment"]
    if not assessment.get("scope") or not assessment.get("rubric") or not assessment.get("protocol"):
        raise ValueError("assessment requires scope, rubric and protocol")
    observations = report.get("observations")
    if not isinstance(observations, dict) or set(observations) != set(DIMENSIONS):
        raise ValueError("baseline must contain exactly the six GUIDO v0.1 dimensions")
    for dimension, observation in observations.items():
        if observation.get("status") not in STATUSES:
            raise ValueError(f"Invalid status for {dimension}")
        if not isinstance(observation.get("evidence", []), list):
            raise ValueError(f"Evidence for {dimension} must be a list")
    if "score" in report or "level" in report or "confidence_percentage" in report:
        raise ValueError("SIAES baseline v0.1 does not assign score, level or confidence percentage")
    return report


def load(path):
    return validate(json.loads(Path(path).read_text(encoding="utf-8")))


def write(report, path):
    validate(report)
    Path(path).write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def compare(before, after):
    validate(before); validate(after)
    keys = ("scope", "rubric", "protocol")
    incompatible = [k for k in keys if before["assessment"][k] != after["assessment"][k]]
    if before["evaluator"]["revision"] != after["evaluator"]["revision"]:
        incompatible.append("evaluator.revision")
    if incompatible:
        raise ValueError("Incompatible baselines: " + ", ".join(incompatible))
    changes = {}
    for dimension in DIMENSIONS:
        old, new = before["observations"][dimension], after["observations"][dimension]
        if old != new:
            changes[dimension] = {
                "from_status": old["status"], "to_status": new["status"],
                "from_evidence": old.get("evidence", []), "to_evidence": new.get("evidence", []),
                "from_limitations": old.get("limitations", []), "to_limitations": new.get("limitations", []),
            }
    return {
        "schema_version": "siaes-compare/0.1",
        "compatible": True,
        "target_revisions": [before["target"]["revision"], after["target"]["revision"]],
        "evaluator_revision": before["evaluator"]["revision"],
        "assessment": {k: before["assessment"][k] for k in keys},
        "changes": changes,
        "interpretation": "Diagnostic delta only; no global improvement or maturity score is inferred.",
    }
