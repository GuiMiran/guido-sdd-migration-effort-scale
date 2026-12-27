"""SIAES diagnostic baseline envelope and compatibility-aware comparison."""

import json
import re
from pathlib import Path

DIMENSIONS = (
    "spec_coverage", "spec_quality", "traceability",
    "invariant_coverage", "domain_extraction", "reconstructability",
)
STATUSES = {"OBSERVED", "NOT_ASSESSED", "NOT_TESTED", "FAILED"}
GRADE_KEYS = {"score", "level", "confidence_percentage"}  # BASE-004, any depth (change 705)
REPOSITORY = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")


def _reject_grades(value, where="baseline"):
    if isinstance(value, dict):
        for key, item in value.items():
            if isinstance(key, str) and key.lower() in GRADE_KEYS:
                raise ValueError(f"SIAES baseline v0.1 does not assign score, level or confidence percentage ({where}.{key})")
            _reject_grades(item, f"{where}.{key}")
    elif isinstance(value, list):
        for item in value:
            _reject_grades(item, where)


def _text_list(value, name):
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise ValueError(f"{name} must be a list of text")


def validate(report):
    if report.get("schema_version") != "siaes-baseline/0.1":
        raise ValueError("Unsupported baseline schema")
    for section in ("target", "evaluator", "assessment"):
        if not isinstance(report.get(section), dict):
            raise ValueError(f"Missing {section}")
    _reject_grades(report)
    for section in ("target", "evaluator"):
        repository = report[section].get("repository")
        if not isinstance(repository, str) or not REPOSITORY.match(repository):
            raise ValueError(f"{section}.repository must be an owner/name repository identity")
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
        _text_list(observation.get("evidence", []), f"Evidence for {dimension}")
        _text_list(observation.get("limitations", []), f"Limitations for {dimension}")
        if observation["status"] == "OBSERVED" and not observation.get("evidence"):
            raise ValueError(f"{dimension} is OBSERVED without evidence")
    boundary = report.get("claim_boundary")
    if not isinstance(boundary, str) or not boundary.strip():
        raise ValueError("claim_boundary must be a non-empty statement")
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
    for section in ("target", "evaluator"):  # CMP-001, GOV-002 (change 705)
        if before[section]["repository"] != after[section]["repository"]:
            incompatible.append(f"{section}.repository")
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
