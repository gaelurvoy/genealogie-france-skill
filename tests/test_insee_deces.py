"""Tests de la recherche locale dans un fichier de décès (données entièrement fictives)."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

import insee_deces as deces  # noqa: E402
from research_common import SourceError  # noqa: E402

HEADER = "nom;prenoms;sexe;date_naissance;code_lieu_naissance;date_deces;numero_acte_deces"
ROWS = [
    "DUPONT;Jean Pierre;1;19340512;75056;20150304;123",
    "DUPONT;Marie;2;19340512;75056;20190101;456",
    "Dupond;Jean;1;19400101;69123;20200101;789",
    "ÉTIENNE;Zoé;2;19211231;13055;19990909;1",
]


class InseeDecesTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.file = Path(self.tmp.name) / "deces.csv"
        self.file.write_text("\n".join([HEADER, *ROWS]) + "\n", encoding="utf-8")

    def test_nom_et_prenom_sans_casse_ni_accent(self):
        result = deces.search([self.file], surname="dupont", given="jean")
        self.assertEqual([m["death_act_number"] for m in result["matches"]], ["123"])
        etienne = deces.search([self.file], surname="Etienne")
        self.assertEqual(len(etienne["matches"]), 1)

    def test_homonymes_et_filtres_de_naissance(self):
        self.assertEqual(len(deces.search([self.file], surname="Dupont")["matches"]), 2)
        self.assertEqual(len(deces.search([self.file], surname="Dupont", birth_date="1934-06")["matches"]), 0)
        self.assertEqual(len(deces.search([self.file], surname="Dupont", birth_date="193405")["matches"]), 2)
        self.assertEqual(len(deces.search([self.file], birth_year="1940")["matches"]), 1)
        self.assertEqual(len(deces.search([self.file], death_year="2019")["matches"]), 1)
        self.assertEqual(len(deces.search([self.file], birth_place_code="75056")["matches"]), 2)

    def test_resultat_vide_ne_pretend_pas_a_la_completude(self):
        result = deces.search([self.file], surname="Inconnu")
        self.assertEqual(result["matches"], [])
        self.assertFalse(result["coverage"]["complete"])
        self.assertEqual(result["rows_scanned"], 4)

    def test_limite_marque_la_troncature(self):
        result = deces.search([self.file], surname="Dupont", limit=1)
        self.assertEqual(len(result["matches"]), 1)
        self.assertTrue(result["coverage"]["truncated"])

    def test_en_tete_inconnu_s_arrete_avec_l_en_tete_lu(self):
        self.file.write_text("a;b;c\nx;y;z\n", encoding="utf-8")
        with self.assertRaises(SourceError) as caught:
            deces.search([self.file], surname="x")
        self.assertIn("En-tête lu", str(caught.exception))

    def test_mappage_explicite(self):
        self.file.write_text("patronyme;naissance\nDURAND;19500101\n", encoding="utf-8")
        result = deces.search([self.file], surname="durand",
                              overrides=deces.parse_overrides(["surname=patronyme", "birth_date=naissance"]))
        self.assertEqual(len(result["matches"]), 1)
        with self.assertRaises(SourceError):
            deces.parse_overrides(["inconnu=x"])

    def test_aucun_critere_et_fichier_absent(self):
        with self.assertRaises(SourceError):
            deces.search([self.file])
        with self.assertRaises(SourceError):
            deces.search([self.file.with_name("absent.csv")], surname="x")

    def test_cli_ecrit_le_json(self):
        out = Path(self.tmp.name) / "resultat.json"
        done = subprocess.run([sys.executable, str(SCRIPTS / "insee_deces.py"), str(self.file),
                               "--surname", "Dupont", "--out", str(out)], capture_output=True, encoding="utf-8")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(len(json.loads(out.read_text(encoding="utf-8"))["matches"]), 2)
        failed = subprocess.run([sys.executable, str(SCRIPTS / "insee_deces.py"), str(self.file)],
                                capture_output=True, encoding="utf-8")
        self.assertEqual(failed.returncode, 1)


if __name__ == "__main__":
    unittest.main()
