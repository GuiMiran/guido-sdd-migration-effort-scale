import json
import tempfile
import unittest
from pathlib import Path

from guido_auditor.baseline import DIMENSIONS, compare, load, validate, write


def sample(target="a"*40, evaluator="b"*40):
    return {
        "schema_version": "siaes-baseline/0.1",
        "target": {"repository": "GuiMiran/spectra", "revision": target},
        "evaluator": {"repository": "GuiMiran/guido-sdd-migration-effort-scale", "revision": evaluator},
        "assessment": {"scope": "spectra governance", "rubric": "GUIDO-v0.1", "protocol": "calibration-v0.1"},
        "observations": {d: {"status": "NOT_TESTED" if d == "reconstructability" else "NOT_ASSESSED",
                             "evidence": [], "limitations": ["pending review"]} for d in DIMENSIONS},
        "claim_boundary": "Diagnostic evidence only; not certification or proof of AGI/general capability.",
    }


class BaselineTests(unittest.TestCase):
    def test_round_trip_is_semantically_reproducible(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "baseline.json"
            write(sample(), path)
            self.assertEqual(load(path), sample())

    def test_missing_reconstruction_is_not_failure(self):
        self.assertEqual(validate(sample())["observations"]["reconstructability"]["status"], "NOT_TESTED")

    def test_rejects_scores(self):
        report = sample(); report["score"] = 100
        with self.assertRaises(ValueError): validate(report)

    def test_compare_preserves_evidence_delta(self):
        before, after = sample(), sample(target="c"*40)
        after["observations"]["traceability"] = {"status": "OBSERVED", "evidence": ["TRACE-001"], "limitations": []}
        delta = compare(before, after)
        self.assertEqual(delta["changes"]["traceability"]["to_evidence"], ["TRACE-001"])
        self.assertNotIn("score", delta)

    def test_compare_rejects_changed_evaluator(self):
        with self.assertRaisesRegex(ValueError, "evaluator.revision"):
            compare(sample(), sample(evaluator="c"*40))

    def test_compare_rejects_changed_protocol(self):
        other = sample(); other["assessment"]["protocol"] = "weaker-v2"
        with self.assertRaisesRegex(ValueError, "protocol"):
            compare(sample(), other)



# Change 705 · regressions for defects D1–D7 of change 702 (written before the fix)
def valid(**over):  # T002
    report = sample(**over)
    report["claim_boundary"] = "Diagnostic evidence only; not certification or proof of AGI/general capability."
    return report


class Revalidation705Tests(unittest.TestCase):
    def assert_rejected(self, report, *words):
        with self.assertRaises(ValueError) as ctx:
            validate(report)
        for word in words:
            self.assertIn(word, str(ctx.exception))

    def test_d1_compare_rejects_other_target_repository(self):  # T003 · FR-001
        before, after = valid(), valid(target="c" * 40)
        after["target"]["repository"] = "someone/else"
        with self.assertRaises(ValueError) as ctx:
            compare(before, after)
        self.assertIn("target.repository", str(ctx.exception))

    def test_d4_compare_rejects_other_evaluator_repository(self):  # T004 · FR-002
        before, after = valid(), valid(target="c" * 40)
        after["evaluator"]["repository"] = "someone/evaluator"
        with self.assertRaises(ValueError) as ctx:
            compare(before, after)
        self.assertIn("evaluator.repository", str(ctx.exception))

    def test_d2_rejects_nested_grade_keys(self):  # T005 · FR-003
        report = valid(); report["observations"]["spec_quality"]["score"] = 87
        self.assert_rejected(report, "score")
        report = valid(); report["assessment"]["Level"] = "G3"
        self.assert_rejected(report, "Level")
        report = valid(); report["target"]["confidence_percentage"] = 90
        self.assert_rejected(report, "confidence_percentage")
        report = valid(); report["observations"]["spec_quality"]["limitations"] = ["no score assigned"]
        validate(report)  # words inside text are allowed (U1)

    def test_d3_requires_repository_identities(self):  # T006 · FR-004
        for section in ("target", "evaluator"):
            report = valid(); del report[section]["repository"]
            self.assert_rejected(report, f"{section}.repository")
            report = valid(); report[section]["repository"] = "not a repo"
            self.assert_rejected(report, f"{section}.repository")

    def test_d5_observed_requires_evidence(self):  # T007 · FR-005
        report = valid()
        report["observations"]["traceability"] = {"status": "OBSERVED", "evidence": [], "limitations": []}
        self.assert_rejected(report, "traceability")
        for status in ("NOT_TESTED", "NOT_ASSESSED", "FAILED"):  # U2
            report = valid()
            report["observations"]["traceability"] = {"status": status, "evidence": [], "limitations": []}
            validate(report)

    def test_d6_limitations_must_be_text_list(self):  # T008 · FR-006
        report = valid(); report["observations"]["spec_quality"]["limitations"] = 5
        self.assert_rejected(report, "spec_quality")
        report = valid(); report["observations"]["spec_quality"]["evidence"] = [1]
        self.assert_rejected(report, "spec_quality")

    def test_d7_requires_claim_boundary(self):  # T009 · FR-007
        report = valid(); report["claim_boundary"] = ""
        self.assert_rejected(report, "claim_boundary")
        report = valid(); del report["claim_boundary"]
        self.assert_rejected(report, "claim_boundary")


if __name__ == "__main__":
    unittest.main()
