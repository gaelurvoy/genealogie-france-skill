"""Cohérence entre le registre des sources de chaque pays et son catalogue lisible."""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAYS = sorted(p.parent.name for p in (ROOT / "references" / "pays").glob("*/sources.json") if not p.parent.name.startswith("_"))

REQUIRED = {
    "id", "name", "url", "publisher", "category", "coverage", "access", "level", "basis",
}


class SourcesPaysTests(unittest.TestCase):
    def test_au_moins_un_pays(self):
        self.assertIn("fr", PAYS)

    def charger(self, code):
        base = ROOT / "references" / "pays" / code
        data = json.loads((base / "sources.json").read_text(encoding="utf-8"))
        md = (base / "sources-de-depart.md").read_text(encoding="utf-8")
        return data, md

    def test_date_de_verification(self):
        for code in PAYS:
            with self.subTest(pays=code):
                data, _ = self.charger(code)
                self.assertRegex(data["verified_on"], r"^\d{4}-\d{2}-\d{2}$")

    def test_champs_obligatoires_et_niveaux(self):
        for code in PAYS:
            data, _ = self.charger(code)
            levels = set(data["levels"])
            for entry in data["sources"]:
                with self.subTest(pays=code, source=entry.get("id")):
                    self.assertEqual(REQUIRED - set(entry), set())
                    self.assertIn(entry["level"], levels)

    def test_identifiants_uniques(self):
        for code in PAYS:
            with self.subTest(pays=code):
                data, _ = self.charger(code)
                ids = [entry["id"] for entry in data["sources"]]
                self.assertEqual(len(ids), len(set(ids)))

    def test_chaque_source_est_decrite_dans_le_catalogue(self):
        for code in PAYS:
            data, md = self.charger(code)
            for entry in data["sources"]:
                with self.subTest(pays=code, source=entry["id"]):
                    self.assertIn(f"`{entry['id']}`", md)
                    if entry["url"]:
                        self.assertIn(entry["url"], md)

    def test_niveau_verifie_exige_une_base(self):
        for code in PAYS:
            data, _ = self.charger(code)
            for entry in data["sources"]:
                with self.subTest(pays=code, source=entry["id"]):
                    if entry["level"] != "non-verifie":
                        self.assertTrue(entry["basis"], "un niveau vérifié doit citer ce qui a été lu")
                    for url in entry["basis"]:
                        self.assertTrue(re.match(r"^https://", url))

    def test_les_niveaux_sont_documentes_dans_le_catalogue(self):
        for code in PAYS:
            data, md = self.charger(code)
            for level in data["levels"]:
                with self.subTest(pays=code, level=level):
                    self.assertIn(f"`{level}`", md)


if __name__ == "__main__":
    unittest.main()
