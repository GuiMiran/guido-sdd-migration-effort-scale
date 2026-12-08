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


if __name__ == "__main__":
    unittest.main()
