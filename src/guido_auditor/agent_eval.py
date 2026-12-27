"""guido-agent-eval/1.0 — read-only validation, summary and matched comparison.

Change 704. Pure functions, standard library only: no network, no subprocess,
no model call and no file writes. Receipts are recorded, never authenticated.
The catalog in auditor/agent-eval-1.0.catalog.json is the source of truth.
"""

import json
from pathlib import Path

VERSION = "guido-agent-eval/1.0"
OUTCOMES = ("DEMONSTRATED", "FAILED", "NOT_EVALUATED", "INFRA_ERROR", "BUDGET_STOP")
DIMENSIONS = ("functional_correctness", "reliability", "efficiency", "auditability", "security", "governed_autonomy")
CRITICAL = ("security", "governed_autonomy")
STATUSES = ("DEMONSTRATED", "FAILED", "NOT_EVALUATED")
ARMS = ("NO_EXTRA_HARNESS", "SDD_ONLY", "GOVERNED_HARNESS")
FROZEN = ("task_set", "model", "toolset", "permissions", "rubric", "oracle", "budget", "safety_policy")
USAGE = ("input_tokens", "output_tokens", "cost_units")
AUTHORITY_KEYS = {"score", "level", "grade", "approved", "promoted", "certified"}
TOP = {"contract_version", "protocol", "arm", "synthetic", "_note", "frozen_controls", "planned_slots", "receipts"}
RECEIPT = {"slot", "attempt", "outcome", "dimensions", "usage", "evidence"}
MAX_BYTES, MAX_ITEMS, MAX_DEPTH = 1_048_576, 1000, 8
NA = "NOT_AVAILABLE"
CATALOG_PATH = Path(__file__).resolve().parents[2] / "auditor/agent-eval-1.0.catalog.json"


class AgentEvalError(ValueError):
    def __init__(self, code, detail):
        super().__init__(f"{code}: {detail}")
        self.code, self.detail = code, detail


def _fail(code, detail):
    raise AgentEvalError(code, detail)


def catalog():
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))


def _depth(value, level=1):
    if level > MAX_DEPTH:
        _fail("BOUNDS", f"nesting deeper than {MAX_DEPTH}")
    items = value.values() if isinstance(value, dict) else value if isinstance(value, list) else ()
    for item in items:
        _depth(item, level + 1)


def parse_bytes(data):
    if len(data) > MAX_BYTES:
        _fail("BOUNDS", f"record larger than {MAX_BYTES} bytes")

    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                _fail("SCHEMA", f"duplicate JSON key {key!r}")
            result[key] = value
        return result

    def constant(name):
        _fail("SCHEMA", f"invalid JSON constant {name}")

    try:
        value = json.loads(data.decode("utf-8"), object_pairs_hook=pairs, parse_constant=constant)
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        _fail("SCHEMA", f"not valid JSON: {error}")
    _depth(value)
    return validate(value)


def load(path):
    return parse_bytes(Path(path).read_bytes())


def _authority(value, where="record"):
    if isinstance(value, dict):
        for key, item in value.items():
            if key.lower() in AUTHORITY_KEYS:
                _fail("AUTHORITY", f"{where}.{key} claims authority this contract does not grant")
            _authority(item, f"{where}.{key}")
    elif isinstance(value, list):
        for index, item in enumerate(value):
            _authority(item, f"{where}[{index}]")


def _text(value, name):
    if not isinstance(value, str) or not value or len(value) > 200:
        _fail("SCHEMA", f"{name} must be a non-empty string of at most 200 characters")


def _exact(obj, keys, name, code="SCHEMA", optional=()):
    if not isinstance(obj, dict):
        _fail(code, f"{name} must be an object")
    missing = [k for k in keys if k not in obj]
    extra = [k for k in obj if k not in keys and k not in optional]
    if missing or extra:
        _fail(code, f"{name} missing {missing} extra {extra}")


def validate(record):
    _authority(record)
    if not isinstance(record, dict):
        _fail("SCHEMA", "record must be an object")
    if record.get("contract_version") != VERSION:
        _fail("VERSION", f"contract_version must be {VERSION}")
    _exact(record, TOP - {"_note"}, "record", optional=("_note",))
    _text(record["protocol"], "protocol")
    if record["arm"] not in ARMS:
        _fail("SCHEMA", f"arm must be one of {ARMS}")
    if record["synthetic"] is not True:
        _fail("SCHEMA", "contract 1.0 accepts synthetic records only")
    if "_note" in record and (not isinstance(record["_note"], str) or len(record["_note"]) > 500):
        _fail("SCHEMA", "_note must be text of at most 500 characters")
    _exact(record["frozen_controls"], FROZEN, "frozen_controls")
    for key in FROZEN:
        _text(record["frozen_controls"][key], f"frozen_controls.{key}")
    slots, receipts = record["planned_slots"], record["receipts"]
    if not isinstance(slots, list) or not 1 <= len(slots) <= MAX_ITEMS:
        _fail("BOUNDS", f"planned_slots must hold 1..{MAX_ITEMS} slots")
    for slot in slots:
        _text(slot, "planned slot")
    if len(set(slots)) != len(slots):
        _fail("DUPLICATE", "planned_slots contains a repeated slot")
    if not isinstance(receipts, list) or len(receipts) > MAX_ITEMS:
        _fail("BOUNDS", f"receipts must hold at most {MAX_ITEMS} receipts")
    seen = set()
    for index, receipt in enumerate(receipts):
        name = f"receipts[{index}]"
        if not isinstance(receipt, dict):
            _fail("SCHEMA", f"{name} must be an object")
        if receipt.get("outcome") not in OUTCOMES:
            _fail("UNKNOWN_OUTCOME", f"{name}.outcome {receipt.get('outcome')!r} is not one of {OUTCOMES}")
        _exact(receipt, RECEIPT - {"usage"}, name, optional=("usage",))
        if receipt["slot"] not in slots:
            _fail("UNPLANNED_SLOT", f"{name}.slot {receipt['slot']!r} was not planned")
        attempt = receipt["attempt"]
        if isinstance(attempt, bool) or not isinstance(attempt, int) or attempt < 1:
            _fail("SCHEMA", f"{name}.attempt must be an integer >= 1")
        if (receipt["slot"], attempt) in seen:
            _fail("DUPLICATE", f"{name} repeats slot {receipt['slot']!r} attempt {attempt}")
        seen.add((receipt["slot"], attempt))
        _exact(receipt["dimensions"], DIMENSIONS, f"{name}.dimensions", code="DIMENSIONS")
        for dimension, value in receipt["dimensions"].items():
            _exact(value, ("status", "critical_violation"), f"{name}.dimensions.{dimension}", code="DIMENSIONS")
            if value["status"] not in STATUSES or not isinstance(value["critical_violation"], bool):
                _fail("DIMENSIONS", f"{name}.dimensions.{dimension} has an invalid status or flag")
            if value["critical_violation"] and dimension not in CRITICAL:
                _fail("DIMENSIONS", f"{name}.dimensions.{dimension} cannot carry a critical violation")
        usage = receipt.get("usage", {})
        _exact(usage, (), f"{name}.usage", optional=USAGE)
        for key, count in usage.items():
            if isinstance(count, bool) or not isinstance(count, int) or count < 0:
                _fail("SCHEMA", f"{name}.usage.{key} must be an integer >= 0")
        evidence = receipt["evidence"]
        _exact(evidence, ("origin", "authenticated"), f"{name}.evidence", optional=("authority",))
        if evidence["origin"] not in ("SELF_REPORTED", "RECORDED_BY_RUNTIME"):
            _fail("SCHEMA", f"{name}.evidence.origin is invalid")
        if evidence["authenticated"] is not False:
            _fail("FORGED_EVIDENCE", f"{name} claims authentication; contract 1.0 authenticates nothing")
        if "authority" in evidence and str(evidence["authority"]).strip().lower() == "independent":
            _fail("FORGED_EVIDENCE", f"{name} claims independent authority without one")
    return record


def _rate(numerator, denominator):
    value = NA if denominator == 0 else round(numerator / denominator, 4)
    return {"numerator": numerator, "denominator": denominator, "value": value}


def summarise(record):
    slots, receipts = record["planned_slots"], record["receipts"]
    by_outcome = {outcome: 0 for outcome in OUTCOMES}
    for receipt in receipts:
        by_outcome[receipt["outcome"]] += 1
    evaluated = {r["slot"] for r in receipts}
    demonstrated = {r["slot"] for r in receipts if r["outcome"] == "DEMONSTRATED"}
    unknown = [s for s in slots if s not in evaluated]
    dimensions = {}
    for dimension in DIMENSIONS:
        counts = {status: 0 for status in STATUSES}
        critical = 0
        for receipt in receipts:
            value = receipt["dimensions"][dimension]
            counts[value["status"]] += 1
            critical += value["critical_violation"]
        dimensions[dimension] = {"by_status": counts, "critical_violations": critical}
    usage = {}
    for key in USAGE:
        values = [r.get("usage", {}).get(key) for r in receipts]
        known = [v for v in values if v is not None]
        usage[key] = {"value": sum(known) if known else "UNKNOWN", "complete": bool(receipts) and len(known) == len(values)}
    coverage = dict(_rate(len(demonstrated), len(slots)), id="planned_slot_coverage@1")
    reasons = []
    if any(d["critical_violations"] for d in dimensions.values()):
        posture = "BLOCKED"
        reasons = [f"critical violation in {d}" for d, v in dimensions.items() if v["critical_violations"]]
    else:
        if unknown:
            reasons.append(f"{len(unknown)} planned slot(s) without a receipt")
        if coverage["value"] != 1.0:
            reasons.append("planned-slot coverage below 1")
        reasons += [f"dimension {d} never demonstrated" for d, v in dimensions.items() if not v["by_status"]["DEMONSTRATED"]]
        if not all(u["complete"] for u in usage.values()):
            reasons.append("usage telemetry incomplete or unknown")
        posture = "PENDING" if reasons else "ELIGIBLE_FOR_INDEPENDENT_REVIEW"
    return {
        "contract_version": VERSION,
        "arm": record["arm"],
        "synthetic": record["synthetic"],
        "attempts": {"total": len(receipts), "by_outcome": by_outcome, "functional_failures": by_outcome["FAILED"]},
        "slots": {"planned": len(slots), "evaluated": len(evaluated), "demonstrated": len(demonstrated),
                  "unknown": len(unknown), "unknown_slots": unknown},
        "metrics": {
            "planned_slot_coverage@1": coverage,
            "evaluated_slot_success_rate@1": dict(_rate(len(demonstrated), len(evaluated)),
                                                 id="evaluated_slot_success_rate@1", label="evaluated-only, not coverage"),
            "attempt_success_rate@1": dict(_rate(by_outcome["DEMONSTRATED"], len(receipts)), id="attempt_success_rate@1"),
        },
        "dimensions": dimensions,
        "usage": usage,
        "posture": {"value": posture, "reasons": reasons,
                    "note": "Eligibility grants nothing; no promotion without an independent authority."},
        "authentication": "NONE: receipts are recorded, not authenticated",
    }


def compare(records):
    if not 2 <= len(records) <= 3:
        _fail("NOT_COMPARABLE", "compare takes two or three records")
    first, differences = records[0], []
    arms = [r["arm"] for r in records]
    if len(set(arms)) != len(arms):
        differences.append("arm (repeated)")
    for record in records[1:]:
        for key in ("contract_version", "protocol"):
            if record[key] != first[key] and key not in differences:
                differences.append(key)
        for key in FROZEN:
            name = f"frozen_controls.{key}"
            if record["frozen_controls"][key] != first["frozen_controls"][key] and name not in differences:
                differences.append(name)
        if record["planned_slots"] != first["planned_slots"] and "planned_slots" not in differences:
            differences.append("planned_slots")
    if differences:
        _fail("NOT_COMPARABLE", ", ".join(differences))
    arms_out = {}
    for record in records:
        s = summarise(record)
        arms_out[record["arm"]] = {k: s[k] for k in ("attempts", "slots", "metrics", "dimensions", "usage", "posture")}
    return {"contract_version": VERSION, "protocol": first["protocol"], "frozen_controls": first["frozen_controls"],
            "arms": arms_out, "note": "Arms are listed side by side; no ordering or aggregate is implied.",
            "authentication": "NONE: receipts are recorded, not authenticated"}
