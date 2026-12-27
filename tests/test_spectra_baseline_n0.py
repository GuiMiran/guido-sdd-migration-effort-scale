"""Change 706 · SPECTRA N=0 baseline: load, honesty, reproducibility and incompatible comparisons."""
import copy
import hashlib
import unittest
from pathlib import Path

from guido_auditor.baseline import compare, load

ROOT = Path(__file__).resolve().parents[1]
N0 = ROOT / "baselines/spectra/n0"


class SpectraBaselineN0Tests(unittest.TestCase):
    def setUp(self):
        self.n0 = load(N0 / "baseline-n0.json")

    def test_pinned_revisions(self):
        self.assertEqual(self.n0["target"], {"repository": "GuiMiran/spectra",
                                             "revision": "707be422acd8413bbb2f3f9e58f10238a4a2d145"})
        self.assertEqual(self.n0["evaluator"]["revision"], "95adda7760e11d6ed4627effc0677f6c13fd1acd")
        self.assertEqual((self.n0["assessment"]["rubric"], self.n0["assessment"]["protocol"]),
                         ("GUIDO-v0.1", "calibration-v0.1"))

    def test_claims_only_what_is_supported(self):
        statuses = {k: v["status"] for k, v in self.n0["observations"].items()}
        self.assertEqual(statuses.pop("reconstructability"), "NOT_TESTED")
        self.assertEqual(set(statuses.values()), {"NOT_ASSESSED"})
        for name, observation in self.n0["observations"].items():
            self.assertTrue(observation["limitations"], name)
        self.assertFalse(self.n0["independence"]["independent"])
        self.assertEqual(self.n0["independence"]["reviewers"], 1)

    def test_markdown_matches_json(self):
        text = (N0 / "baseline-n0.md").read_text(encoding="utf-8")
        for name, observation in self.n0["observations"].items():
            self.assertIn(f"| {name} | {observation['status']} |", text)
        self.assertIn(self.n0["target"]["revision"], text)
        self.assertIn(self.n0["evaluator"]["revision"], text)

    def test_inventory_digests_match_stored_files(self):
        for name, digest in self.n0["inventory"]["files"].items():
            self.assertEqual(hashlib.sha256((N0 / name).read_bytes()).hexdigest(), digest, name)

    def test_self_comparison_has_no_changes(self):
        result = compare(self.n0, copy.deepcopy(self.n0))
        self.assertTrue(result["compatible"])
        self.assertEqual(result["changes"], {})

    def test_incompatible_variants_are_rejected(self):
        variants = {
            "evaluator.revision": lambda b: b["evaluator"].__setitem__("revision", "c" * 40),
            "rubric": lambda b: b["assessment"].__setitem__("rubric", "GUIDO-v0.2"),
            "protocol": lambda b: b["assessment"].__setitem__("protocol", "calibration-v0.2"),
            "scope": lambda b: b["assessment"].__setitem__("scope", "whole-repository"),
            "target.repository": lambda b: b["target"].__setitem__("repository", "GuiMiran/other"),
        }
        for field, change in variants.items():
            other = copy.deepcopy(self.n0)
            change(other)
            with self.assertRaises(ValueError, msg=field) as ctx:
                compare(self.n0, other)
            self.assertIn(field, str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
