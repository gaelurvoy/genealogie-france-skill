"""Cohérence entre le registre des sources françaises et son catalogue lisible."""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JSON_PATH = ROOT / "references" / "pays" / "fr" / "sources.json"
MD_PATH = ROOT / "references" / "pays" / "fr" / "sources-de-depart.md"

REQUIRED = {
    "id", "name", "url", "publisher", "category", "coverage", "access", "level", "basis",
}


class SourcesFrTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
        cls.md = MD_PATH.read_text(encoding="utf-8")

    def test_date_de_verification(self):
        self.assertRegex(self.data["verified_on"], r"^\d{4}-\d{2}-\d{2}$")

    def test_champs_obligatoires_et_niveaux(self):
        levels = set(self.data["levels"])
        for entry in self.data["sources"]:
            with self.subTest(source=entry.get("id")):
                self.assertEqual(REQUIRED - set(entry), set())
                self.assertIn(entry["level"], levels)

    def test_identifiants_uniques(self):
        ids = [entry["id"] for entry in self.data["sources"]]
        self.assertEqual(len(ids), len(set(ids)))

    def test_chaque_source_est_decrite_dans_le_catalogue(self):
        for entry in self.data["sources"]:
            with self.subTest(source=entry["id"]):
                self.assertIn(f"`{entry['id']}`", self.md)
                if entry["url"]:
                    self.assertIn(entry["url"], self.md)

    def test_niveau_verifie_exige_une_base(self):
        for entry in self.data["sources"]:
            with self.subTest(source=entry["id"]):
                if entry["level"] != "non-verifie":
                    self.assertTrue(entry["basis"], "un niveau vérifié doit citer ce qui a été lu")
                for url in entry["basis"]:
                    self.assertTrue(re.match(r"^https://", url))

    def test_les_niveaux_sont_documentes_dans_le_catalogue(self):
        for level in self.data["levels"]:
            with self.subTest(level=level):
                self.assertIn(f"`{level}`", self.md)


if __name__ == "__main__":
    unittest.main()
