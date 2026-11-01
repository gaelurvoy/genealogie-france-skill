"""Contrôle de structure des fichiers d'évaluation (evals/*.yaml)."""

from __future__ import annotations

import unittest
from pathlib import Path

try:
    import yaml
except ImportError:  # PyYAML est facultatif pour le reste des tests
    yaml = None

EVALS = Path(__file__).resolve().parent.parent / "evals"


@unittest.skipIf(yaml is None, "PyYAML non installé")
class EvalFilesTests(unittest.TestCase):
    def load(self):
        files = sorted(EVALS.glob("*.yaml"))
        self.assertTrue(files, "aucun fichier d'évaluation")
        return {path.name: yaml.safe_load(path.read_text(encoding="utf-8")) for path in files}

    def test_structure_des_cas(self):
        ids = set()
        for name, data in self.load().items():
            self.assertEqual(data["skill"], "genealogie-france", name)
            cases = data["logic_cases"]
            self.assertTrue(cases, name)
            for case in cases:
                with self.subTest(file=name, case=case.get("id")):
                    self.assertEqual(set(case), {"id", "request", "expected"})
                    self.assertTrue(case["id"].replace("_", "").isalnum() and case["id"] not in ids)
                    ids.add(case["id"])
                    self.assertTrue(case["request"].strip())
                    self.assertIsInstance(case["expected"], list)
                    self.assertGreaterEqual(len(case["expected"]), 2)
                    self.assertTrue(all(isinstance(item, str) and item.strip() for item in case["expected"]))

    def test_aucun_cyrillique(self):
        for path in EVALS.glob("*.yaml"):
            text = path.read_text(encoding="utf-8")
            self.assertFalse(any("Ѐ" <= char <= "ӿ" for char in text), path.name)


if __name__ == "__main__":
    unittest.main()
