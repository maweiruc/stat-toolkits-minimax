from pathlib import Path
import unittest

from minimax_toolkit.registry_validation import (
    VALID_RISK_SCALES,
    VALID_SOURCE_STATUS,
    load_registry,
    validate_registry,
)


REGISTRY = Path("examples/minimax_rate_registry.yaml")


class RegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = load_registry(REGISTRY)

    def test_registry_passes_strict_validation(self):
        self.assertEqual(validate_registry(REGISTRY, strict=True), [])

    def test_entries_have_valid_enum_fields(self):
        for key, entry in self.registry.items():
            with self.subTest(key=key):
                self.assertIn(entry["risk_scale"], VALID_RISK_SCALES)
                self.assertIn(entry["source_status"], VALID_SOURCE_STATUS)

    def test_testing_entries_use_separation_rate(self):
        for key, entry in self.registry.items():
            tags = set(entry.get("tags", []))
            if "testing" in tags or entry.get("risk_scale") == "separation":
                with self.subTest(key=key):
                    self.assertIn("separation_rate", entry)
                    self.assertNotIn("risk_rate", entry)

    def test_warning_and_applicability_checks_are_nonempty(self):
        for key, entry in self.registry.items():
            with self.subTest(key=key):
                self.assertGreater(len(entry["warnings"]), 0)
                self.assertGreater(len(entry["applicability_checks"]), 0)

    def test_proof_blueprints_are_nonempty(self):
        for key, entry in self.registry.items():
            with self.subTest(key=key):
                self.assertIn("upper_blueprint", entry)
                self.assertIn("lower_blueprint", entry)
                self.assertGreater(len(entry["upper_blueprint"]), 0)
                self.assertGreater(len(entry["lower_blueprint"]), 0)

    def test_no_placeholder_references(self):
        banned = {"todo", "tbd", "unknown"}
        for key, entry in self.registry.items():
            with self.subTest(key=key):
                refs = " ".join(entry.get("references", [])).lower()
                self.assertFalse(any(token in refs for token in banned))


if __name__ == "__main__":
    unittest.main()
