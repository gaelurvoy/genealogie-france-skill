"""Chaque dossier references/pays/<code>/ suit la même structure que la France."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

PAYS = Path(__file__).resolve().parents[1] / "references" / "pays"
OBLIGATOIRES = ("demarches-administratives.md", "juridictions-historiques.md", "noms-et-variantes.md",
                "strategie-de-sources.md", "sources-de-depart.md", "sources.json")


class StructurePaysTests(unittest.TestCase):
    def dossiers(self):
        return sorted(path for path in PAYS.iterdir() if path.is_dir() and not path.name.startswith("__"))

    def test_chaque_pays_a_les_fichiers_obligatoires(self):
        dossiers = self.dossiers()
        self.assertTrue(any(path.name == "fr" for path in dossiers))
        for dossier in dossiers:
            for nom in OBLIGATOIRES:
                with self.subTest(pays=dossier.name, fichier=nom):
                    self.assertTrue((dossier / nom).is_file())

    def test_les_fichiers_markdown_portent_une_section_de_sources(self):
        for dossier in self.dossiers():
            for nom in OBLIGATOIRES:
                if nom.endswith(".md") and nom != "sources-de-depart.md":
                    with self.subTest(pays=dossier.name, fichier=nom):
                        texte = (dossier / nom).read_text(encoding="utf-8")
                        self.assertIn("## Sources consultées", texte)
                        self.assertIn("Vérifié le", texte)

    def test_registres_json_ont_la_meme_forme(self):
        for dossier in self.dossiers():
            with self.subTest(pays=dossier.name):
                data = json.loads((dossier / "sources.json").read_text(encoding="utf-8"))
                self.assertEqual({"version", "verified_on", "levels", "sources"}, set(data))
                self.assertIsInstance(data["sources"], list)


if __name__ == "__main__":
    unittest.main()
