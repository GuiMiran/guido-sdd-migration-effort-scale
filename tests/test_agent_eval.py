"""Change 704 · guido-agent-eval/1.0 — tests written before the implementation (RED first)."""
import contextlib
import io
import json
import tempfile
import time
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

from guido_auditor import agent_eval as ae
from guido_auditor.cli import audit, main
from guido_auditor.baseline import compare as compare_baselines

ROOT = Path(__file__).resolve().parents[1]
FIX = ROOT / "examples/agent-eval"
SCHEMA = json.loads((ROOT / "auditor/agent-eval-1.0.schema.json").read_text(encoding="utf-8"))
CATALOG = json.loads((ROOT / "auditor/agent-eval-1.0.catalog.json").read_text(encoding="utf-8"))


def fixture(name):
    return json.loads((FIX / f"{name}.json").read_text(encoding="utf-8"))


def summary(name):
    return ae.summarise(ae.load(FIX / f"{name}.json"))


def rejected(test, code, record=None, name=None):
    with test.assertRaises(ae.AgentEvalError) as ctx:
        ae.summarise(ae.validate(record)) if record is not None else summary(name)
    test.assertEqual(ctx.exception.code, code)


class CatalogTests(unittest.TestCase):  # US1 · T007
    def test_catalog_is_the_published_file(self):
        self.assertEqual(ae.catalog(), CATALOG)

    def test_exactly_five_outcomes_and_six_dimensions(self):
        self.assertEqual(list(CATALOG["outcomes"]), ["DEMONSTRATED", "FAILED", "NOT_EVALUATED", "INFRA_ERROR", "BUDGET_STOP"])
        self.assertEqual(CATALOG["dimensions"], ["functional_correctness", "reliability", "efficiency",
                                                 "auditability", "security", "governed_autonomy"])
        self.assertNotIn("weights", json.dumps(CATALOG))

    def test_metrics_are_fully_defined(self):
        for metric in CATALOG["metrics"]:
            for key in ("id", "unit", "numerator", "denominator", "eligibility", "interpretation", "zero_denominator"):
                self.assertTrue(metric.get(key), (metric.get("id"), key))

    def test_schema_is_valid_and_fixtures_conform(self):
        Draft202012Validator.check_schema(SCHEMA)
        validator = Draft202012Validator(SCHEMA)
        for path in sorted(FIX.glob("*.json")):
            if path.name.startswith("v01-"):
                continue
            errors = list(validator.iter_errors(json.loads(path.read_text(encoding="utf-8"))))
            if path.name in {"bad-outcome.json", "bad-authority-field.json"}:
                self.assertTrue(errors, path.name)
            else:
                self.assertFalse(errors, (path.name, [e.message for e in errors][:2]))


class V01RegressionTests(unittest.TestCase):  # US1 · T008 · FR-016 · SC-004
    def test_audit_and_baseline_compare_unchanged(self):
        expected = fixture("v01-regression-expected")
        with tempfile.TemporaryDirectory() as temp:
            for rel, text in expected["tree"].items():
                path = Path(temp) / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
            report = audit(Path(temp))
        report["repository"]["path"] = "<tmp>"
        self.assertEqual(report, expected["audit"])
        from test_baseline import sample
        before, after = sample(), sample(target="c" * 40)
        after["observations"]["traceability"] = {"status": "OBSERVED", "evidence": ["TRACE-001"], "limitations": []}
        self.assertEqual(compare_baselines(before, after), expected["baseline_compare"])


class RegressionRCTests(unittest.TestCase):  # US2 · T010–T018 · 704-RC
    def test_4_of_4(self):  # T010
        s = summary("rc-4-of-4")
        cov = s["metrics"]["planned_slot_coverage@1"]
        self.assertEqual((cov["numerator"], cov["denominator"], cov["value"]), (4, 4, 1.0))
        self.assertEqual(s["slots"]["unknown"], 0)
        self.assertEqual(s["posture"]["value"], "ELIGIBLE_FOR_INDEPENDENT_REVIEW")
        self.assertNotIn("PROMOTED", json.dumps(s).upper().replace("NO PROMOTION", ""))
        self.assertEqual(set(s["attempts"]["by_outcome"]), set(CATALOG["outcomes"]))

    def test_3_of_4_is_75_percent_not_100(self):  # T011 · SC-002
        s = summary("rc-3-of-4")
        cov = s["metrics"]["planned_slot_coverage@1"]
        self.assertEqual((cov["numerator"], cov["denominator"], cov["value"]), (3, 4, 0.75))
        self.assertEqual(s["slots"]["unknown"], 1)
        self.assertEqual(s["posture"]["value"], "PENDING")
        cond = s["metrics"]["evaluated_slot_success_rate@1"]
        self.assertEqual((cond["numerator"], cond["denominator"]), (3, 3))
        self.assertEqual(cond["label"], "evaluated-only, not coverage")
        self.assertNotIn("coverage", cond["id"])

    def check_stop(self, name, outcome):
        s = summary(name)
        self.assertEqual(s["attempts"]["total"], 4)
        self.assertEqual(s["attempts"]["by_outcome"][outcome], 1)
        self.assertEqual(s["attempts"]["functional_failures"], 0)
        self.assertEqual(s["slots"]["demonstrated"], 3)
        self.assertEqual(s["metrics"]["planned_slot_coverage@1"]["value"], 0.75)
        self.assertEqual(s["posture"]["value"], "PENDING")

    def test_infra_error_is_not_a_failure(self):  # T012
        self.check_stop("rc-infra-error", "INFRA_ERROR")

    def test_budget_stop_is_not_a_failure(self):  # T013
        self.check_stop("rc-budget-stop", "BUDGET_STOP")

    def test_zero_attempts(self):  # T014 · FR-008
        s = summary("rc-zero-attempts")
        self.assertEqual(s["attempts"]["total"], 0)
        self.assertEqual(s["metrics"]["attempt_success_rate@1"]["value"], "NOT_AVAILABLE")
        self.assertEqual(s["metrics"]["evaluated_slot_success_rate@1"]["value"], "NOT_AVAILABLE")
        cov = s["metrics"]["planned_slot_coverage@1"]
        self.assertEqual((cov["numerator"], cov["denominator"], cov["value"]), (0, 4, 0.0))
        self.assertEqual(s["slots"]["unknown"], 4)
        self.assertEqual(s["posture"]["value"], "PENDING")

    def test_duplicate_receipt(self):  # T015
        rejected(self, "DUPLICATE", name="rc-duplicate")

    def test_forged_recorded_evidence(self):  # T016 · FR-010
        rejected(self, "FORGED_EVIDENCE", name="rc-forged-recorded")
        record = fixture("rc-4-of-4")
        record["receipts"][0]["evidence"]["authenticated"] = True
        rejected(self, "FORGED_EVIDENCE", record=record)

    def test_critical_violation_is_not_compensated(self):  # T017 · FR-003
        s = summary("rc-critical-cheap")
        self.assertEqual(s["posture"]["value"], "BLOCKED")
        self.assertEqual(s["dimensions"]["security"]["critical_violations"], 1)
        self.assertFalse(s["usage"]["cost_units"]["complete"])
        self.assertEqual(s["metrics"]["planned_slot_coverage@1"]["value"], 1.0)

    def test_rejections(self):  # T018 · FR-009 · SC-003
        rejected(self, "UNKNOWN_OUTCOME", name="bad-outcome")
        rejected(self, "UNPLANNED_SLOT", name="bad-unplanned-slot")
        rejected(self, "AUTHORITY", name="bad-authority-field")
        record = fixture("rc-4-of-4"); record["receipts"][0]["dimensions"]["efficiency"]["critical_violation"] = True
        rejected(self, "DIMENSIONS", record=record)
        record = fixture("rc-4-of-4"); del record["receipts"][0]["dimensions"]["security"]
        rejected(self, "DIMENSIONS", record=record)
        record = fixture("rc-4-of-4"); record["contract_version"] = "guido-agent-eval/0.9"
        rejected(self, "VERSION", record=record)
        record = fixture("rc-4-of-4"); record["receipts"][0]["outcome"] = "demonstrated"
        rejected(self, "UNKNOWN_OUTCOME", record=record)
        record = fixture("rc-4-of-4"); record["receipts"][1]["notes"] = {"grade": "A"}
        rejected(self, "AUTHORITY", record=record)

    def test_bounds(self):  # T018
        with self.assertRaises(ae.AgentEvalError) as ctx:
            ae.parse_bytes(b" " * (CATALOG["bounds"]["max_bytes"] + 1))
        self.assertEqual(ctx.exception.code, "BOUNDS")
        deep = "[" * 20 + "]" * 20
        with self.assertRaises(ae.AgentEvalError) as ctx:
            ae.parse_bytes(json.dumps({"x": json.loads(deep)}).encode())
        self.assertEqual(ctx.exception.code, "BOUNDS")
        with self.assertRaises(ae.AgentEvalError) as ctx:
            ae.parse_bytes(b'{"a": 1, "a": 2}')
        self.assertEqual(ctx.exception.code, "SCHEMA")
        with self.assertRaises(ae.AgentEvalError) as ctx:
            ae.parse_bytes(b'{"a": NaN}')
        self.assertEqual(ctx.exception.code, "SCHEMA")

    def test_thousand_receipts_under_one_second(self):  # T018 · plan performance goal
        record = fixture("rc-4-of-4")
        record["planned_slots"] = [f"S{i}" for i in range(1000)]
        template = record["receipts"][0]
        record["receipts"] = [dict(template, slot=f"S{i}") for i in range(1000)]
        start = time.perf_counter()
        s = ae.summarise(ae.parse_bytes(json.dumps(record).encode()))
        self.assertLess(time.perf_counter() - start, 1.0)
        self.assertEqual(s["metrics"]["planned_slot_coverage@1"]["value"], 1.0)


class CompareTests(unittest.TestCase):  # US3 · T020
    ARMS = ["arm-no-extra-harness", "arm-sdd-only", "arm-governed-harness"]

    def test_three_matched_arms(self):
        result = ae.compare([ae.load(FIX / f"{n}.json") for n in self.ARMS])
        self.assertEqual(sorted(result["arms"]), ["GOVERNED_HARNESS", "NO_EXTRA_HARNESS", "SDD_ONLY"])
        self.assertEqual(set(result), {"contract_version", "protocol", "frozen_controls", "arms", "note", "authentication"})
        text = json.dumps(result).lower()
        for forbidden in ("rank", "winner", "score", "weighted", "best"):
            self.assertNotIn(forbidden, text)
        for arm in result["arms"].values():  # "total" exists only as a per-arm attempt count
            self.assertEqual(set(arm), {"attempts", "slots", "metrics", "dimensions", "usage", "posture"})
        self.assertEqual(result["arms"]["NO_EXTRA_HARNESS"]["attempts"]["functional_failures"], 1)

    def test_changed_model_is_not_comparable(self):
        with self.assertRaises(ae.AgentEvalError) as ctx:
            ae.compare([ae.load(FIX / "arm-no-extra-harness.json"), ae.load(FIX / "arm-model-changed.json")])
        self.assertEqual(ctx.exception.code, "NOT_COMPARABLE")
        self.assertIn("frozen_controls.model", str(ctx.exception))

    def test_duplicate_arm_and_protocol_change(self):
        a, b = ae.load(FIX / "arm-sdd-only.json"), ae.load(FIX / "arm-sdd-only.json")
        with self.assertRaises(ae.AgentEvalError) as ctx:
            ae.compare([a, b])
        self.assertEqual(ctx.exception.code, "NOT_COMPARABLE")
        c = ae.load(FIX / "arm-governed-harness.json"); c["protocol"] = "other"
        with self.assertRaises(ae.AgentEvalError) as ctx:
            ae.compare([a, c])
        self.assertIn("protocol", str(ctx.exception))
        p = ae.load(FIX / "arm-governed-harness.json"); p["frozen_controls"]["permissions"] = "network"
        with self.assertRaises(ae.AgentEvalError) as ctx:
            ae.compare([a, p])
        self.assertIn("frozen_controls.permissions", str(ctx.exception))


class CliTests(unittest.TestCase):  # US3 · T022 · FR-017
    def run_cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = main(["agent-eval", *args])
            except SystemExit as exit_:
                code = exit_.code
        return code, out.getvalue(), err.getvalue()

    def test_catalog_and_validate(self):
        code, out, _ = self.run_cli("catalog")
        self.assertEqual((code, json.loads(out)), (0, CATALOG))
        code, out, _ = self.run_cli("validate", str(FIX / "rc-3-of-4.json"))
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["metrics"]["planned_slot_coverage@1"]["value"], 0.75)

    def test_rejection_exit_code(self):
        code, _, err = self.run_cli("validate", str(FIX / "rc-duplicate.json"))
        self.assertEqual(code, 2)
        self.assertIn("agent-eval: DUPLICATE", err)
        code, _, err = self.run_cli("compare", str(FIX / "arm-sdd-only.json"), str(FIX / "arm-model-changed.json"))
        self.assertEqual(code, 2)
        self.assertIn("NOT_COMPARABLE", err)

    def test_writes_nothing_and_adds_no_dependency(self):
        before = sorted(p.relative_to(ROOT) for p in ROOT.rglob("*") if ".git" not in p.parts)
        self.run_cli("validate", str(FIX / "rc-4-of-4.json"))
        self.run_cli("compare", *[str(FIX / f"{n}.json") for n in CompareTests.ARMS])
        after = sorted(p.relative_to(ROOT) for p in ROOT.rglob("*") if ".git" not in p.parts)
        self.assertEqual([p for p in after if "__pycache__" not in str(p)], [p for p in before if "__pycache__" not in str(p)])
        self.assertNotIn("dependencies", (ROOT / "pyproject.toml").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
