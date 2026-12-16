from copy import deepcopy
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from minimax_toolkit.registry_validation import (
    DEFAULT_REGISTRY, load_registry, proof_exists, validate_entry, validate_registry,
)


class RegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = load_registry(DEFAULT_REGISTRY)

    def test_strict(self):
        self.assertEqual(validate_registry(DEFAULT_REGISTRY, strict=True), [])

    def test_invalid_input(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "bad.yaml"
            for content in ("", "[]", "{}", "a: {b: x, b: y}", "a: {}\na: {}",
                            "bad: [", "bad: 1", "bad: {status: []}"):
                with self.subTest(content=content):
                    path.write_text(content)
                    self.assertTrue(validate_registry(path, strict=True))

    def test_rejects_bad_paths(self):
        for command in (["scripts/validate_rate_registry.py"],
                        ["-m", "minimax_toolkit.registry_validation"]):
            result = subprocess.run([sys.executable, *command, "missing.yaml", "--strict"],
                                    text=True, capture_output=True)
            self.assertEqual(result.returncode, 1)
            self.assertIn("ERROR:", result.stderr)

    def test_scale_and_evidence(self):
        original = self.registry["nonparametric_testing_sobolev_l2"]
        for changes in ({"risk_rate": "1"}, {"error_rate": "1"}, {"lower": None},
                        {"known": "noise"}, {"upper": {"method": "x"}},
                        {"upper": dict(original["upper"], proof="topics/testing.md#missing")},
                        {"lower": dict(original["lower"], evidence="cited")}):
            with self.subTest(changes=changes):
                self.assertTrue(validate_entry("trial", dict(original, **changes), strict=True))

    def test_kind_and_exactness(self):
        for key, new_field in (("nonparametric_testing_sobolev_l2", "risk_rate"),
                               ("holder_regression_global_l2", "separation_rate")):
            entry = deepcopy(self.registry[key])
            old_field = "risk_rate" if new_field == "separation_rate" else "separation_rate"
            for changes in ({"kind": []}, {"kind": "other"}, {"status": "exact"},
                            {"exactness": "unsupported"}):
                with self.subTest(key=key, changes=changes):
                    self.assertTrue(validate_entry("trial", dict(entry, **changes), strict=True))
            entry[new_field] = entry.pop(old_field)
            self.assertTrue(validate_entry("trial", entry, strict=True))
        infinite = dict(self.registry["epsilon_contaminated_mean"], kind="testing")
        self.assertTrue(validate_entry("trial", infinite, strict=True))

    def test_only_public_proofs(self):
        directory = DEFAULT_REGISTRY.parent
        self.assertTrue(proof_exists(directory, "topics/estimation.md#gaussian-location"))
        for link in ("../README.md", "../references/README.md", "topics/estimation.md",
                     "topics/../topics/estimation.md#gaussian-location",
                     "../problems/latex_inbox/problem_004/solution.md",
                     "../examples/problem_001/notes.md", "../examples/problem_003/solution.md#"):
            with self.subTest(link=link):
                self.assertFalse(proof_exists(directory, link))
        with TemporaryDirectory() as tmp:
            topics = Path(tmp) / "topics"
            topics.mkdir()
            (topics / "alias.md").symlink_to((directory / "topics/estimation.md").resolve())
            self.assertFalse(proof_exists(Path(tmp), "topics/alias.md#gaussian-location"))

    def test_partial_cannot_claim_final_rate(self):
        key = "matrix_completion_frobenius_normalized"
        entry = deepcopy(self.registry[key])
        self.assertIn("gap", entry)
        self.assertTrue(validate_entry(key, dict(entry, risk_rate="1"), strict=True))

        # A report may look matched numerically without two verified proofs.
        entry["status"] = "reported"
        entry["upper"].update(evidence="reported", source="Example, Theorem 1")
        self.assertEqual(validate_entry(key, entry, strict=True), [])
        del entry["gap"]
        entry.update(status="order", risk_rate="1")
        for side in ("upper", "lower"):
            del entry[side]["bound"]
        self.assertTrue(validate_entry(key, entry, strict=True))

    def test_source_locations(self):
        original = self.registry["classification_margin_smoothness"]
        for side in ("upper", "lower"):
            record = deepcopy(original)
            del record[side]["source"]
            errors = validate_entry("trial", record, strict=True)
            self.assertEqual(bool(errors), record[side]["evidence"] != "derived")
            for bad_source in ("TODO", "authors only", "unknown, Theorem 1",
                               "Audibert and Tsybakov (2007), TODO", None):
                with self.subTest(side=side, source=bad_source):
                    record[side]["source"] = bad_source
                    self.assertTrue(validate_entry("trial", record, strict=True))

    def test_single_sided_evidence(self):
        for keep, drop in (("upper", "lower"), ("lower", "upper")):
            entry = deepcopy(self.registry["matrix_completion_frobenius_normalized"])
            entry["status"] = keep + "_only"
            del entry[drop]
            self.assertEqual(validate_entry("trial", entry, strict=True), [])
            del entry[keep]["bound"]
            self.assertTrue(validate_entry("trial", entry, strict=True))
