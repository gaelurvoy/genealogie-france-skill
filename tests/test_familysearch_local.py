"""Tests synthétiques de l'analyse locale de fragments FamilySearch (sans réseau)."""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

import familysearch as fs  # noqa: E402
import register_search  # noqa: E402
import research_common as common  # noqa: E402
from familysearch import compile_patterns  # noqa: E402

IMAGE_URL = "https://www.familysearch.org/ark:/61903/3:1:TEST-IMAGE"
ROW_URL = "https://www.familysearch.org/ark:/61903/1:1:TEST-ROW"


def sample_fragment():
    return {
        "url": "https://www.familysearch.org/en/search/record/results",
        "scope": {"description": "Une ligne pertinente (exemple fictif)"},
        "captured_at": "2026-11-01T12:00:00Z",
        "rows": [{
            "url": ROW_URL,
            "name": "Jean Dupont",
            "text": "Baptême fictif, 1750. Père : Pierre Dupont. Mère : Marie Martin.",
            "people": [{"name": "Jean Dupont", "label": "Enfant"},
                       {"name": "Marie Martin", "label": "Mère"}],
        }],
    }


class LocalEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.directory = Path(self.tmp.name)
        self.fragment = self.directory / "fragment.json"

    def snapshot(self, **changes):
        return {"url": IMAGE_URL, "scope": {"frame": 42, "description": "une ligne pertinente"},
                "captured_at": "2026-11-01T12:00:00Z", "rows": [], **changes}

    def init_case(self):
        case = self.directory / "case"
        initialized = subprocess.run([sys.executable, str(SCRIPTS / "init_case.py"), "--case-dir", str(case),
                                      "--research-question", "Vérifier un acte"], capture_output=True, encoding="utf-8")
        self.assertEqual(initialized.returncode, 0, initialized.stderr)
        return case

    def test_fragment_cible_trouve_les_proches_sans_reseau_ni_identifiant_invente(self):
        row = {"url": IMAGE_URL, "observed_id": "DGS:42:7", "name": "Jean Dupont",
               "text": "Principal Jean Dupont ; Conjointe Marie Martin",
               "people": [{"name": "Jean Dupont", "label": "Principal"},
                          {"name": "Marie Martin", "label": "Conjointe"}]}
        common.save_json(self.fragment, self.snapshot(rows=[row]))
        with patch.object(common, "SourceClient", side_effect=AssertionError("client réseau")), \
                patch("urllib.request.OpenerDirector.open", side_effect=AssertionError("requête réseau")):
            result = fs.browser_import([self.fragment, self.fragment], compile_patterns(surnames=["Martin"]))
        self.assertEqual(result["coverage"]["observed_rows"], 1)
        self.assertFalse(result["coverage"]["complete"])
        self.assertEqual(result["hits"]["Martin"][0]["pid"], "observed-2")
        self.assertFalse(result["hits"]["Martin"][0]["principal"])
        record = result["candidates"][0]["record"]
        self.assertEqual(record["raw"]["browser_row"], row)
        self.assertNotIn("rels", record)
        output = self.directory / "analysis.json"
        common.save_json(output, result)
        case = self.init_case()
        protected = {name: (case / name).read_bytes() for name in
                     ("person-register.csv", "claims-register.csv", "relationship-register.csv")}
        self.assertEqual(register_search.register(case, output, "objectif")["added_artifacts"], 1)
        self.assertEqual(register_search.register(case, output, "objectif")["added_artifacts"], 0)
        _, rows = register_search.read_register(case / "artifact-register.csv", "artifact_id")
        reference = json.loads(rows[0]["archival_reference"])
        self.assertEqual(reference["RID"], "")
        self.assertEqual(reference["local_observation_id"], "browser-observation:DGS:42:7")
        self.assertEqual(rows[0]["source_url_or_path"], IMAGE_URL)
        self.assertEqual(rows[0]["independence_group"], "")
        for name, content in protected.items():
            self.assertEqual((case / name).read_bytes(), content)
        audit = subprocess.run([sys.executable, str(SCRIPTS / "audit_evidence.py"), "--case-dir", str(case), "--json"],
                               capture_output=True, encoding="utf-8")
        self.assertEqual(audit.returncode, 0, audit.stdout + audit.stderr)
        self.assertEqual(json.loads(audit.stdout)["errors"], [])

    def test_fragment_vide_reste_non_resolu(self):
        common.save_json(self.fragment, self.snapshot())
        result = fs.browser_import([self.fragment], [])
        self.assertEqual(result["coverage"]["unresolved_pages"], [IMAGE_URL])
        self.assertEqual(result["coverage"]["not_indexed_pages"], [])
        self.assertFalse(result["coverage"]["complete"])
        output = self.directory / "analysis.json"
        common.save_json(output, result)
        self.assertEqual(register_search.register(self.init_case(), output, "objectif")["result_status"], "partial")

    def test_non_indexe_exige_un_message_de_la_source_et_ne_couvre_pas_le_livre(self):
        common.save_json(self.fragment, self.snapshot(index_state="not-indexed"))
        with self.assertRaises(common.SourceError):
            fs.browser_import([self.fragment], [])
        common.save_json(self.fragment, self.snapshot(index_state="not-indexed", state_evidence="Cette image n'a pas été indexée."))
        result = fs.browser_import([self.fragment], [])
        self.assertEqual(result["coverage"]["not_indexed_pages"], [IMAGE_URL])
        self.assertFalse(result["coverage"]["complete"])

    def test_json_vide_et_lignes_en_chargement_ne_sont_pas_des_observations_reussies(self):
        for snapshot in ({}, self.snapshot(loading=True, rows=[{"name": "Jean", "text": "Jean"}])):
            with self.subTest(snapshot=snapshot):
                common.save_json(self.fragment, snapshot)
                with self.assertRaises(common.SourceError):
                    fs.browser_import([self.fragment], [])
        common.save_json(self.fragment, self.snapshot(loading=True))
        self.assertEqual(fs.browser_import([self.fragment], [])["coverage"]["unresolved_pages"], [IMAGE_URL])

    def test_couverture_non_resolue_ne_peut_pas_etre_importee_comme_non_trouvee(self):
        output = self.directory / "analysis.json"
        common.save_json(output, {"source": "familysearch", "candidates": [],
                                  "coverage": {"complete": True, "unresolved_pages": [IMAGE_URL]}})
        self.assertEqual(register_search.register(self.init_case(), output, "objectif")["result_status"], "partial")

    def test_noms_observes_et_texte_sont_cherchables_localement(self):
        snapshot = sample_fragment()
        common.save_json(self.fragment, snapshot)
        patterns = compile_patterns({"surnames": {"mere": "Martin", "pere": r"\bPierre Dupont\b"}})
        with patch("urllib.request.OpenerDirector.open", side_effect=AssertionError("requête réseau")):
            result = fs.browser_import([self.fragment], patterns)
        self.assertEqual(len(result["candidates"]), 1)
        self.assertFalse(result["hits"]["mere"][0]["principal"])
        self.assertIsNone(result["hits"]["pere"][0]["pid"])
        self.assertEqual(result["candidates"][0]["record"]["raw"]["browser_row"], snapshot["rows"][0])

    def test_fragment_minimal_cherche_le_nom_et_laisse_non_attribuees_les_trouvailles_dans_le_texte(self):
        row = {"url": ROW_URL, "name": "Jean Dupont", "text": "Baptême, 1750. Parrain : Louis Bernard."}
        common.save_json(self.fragment, self.snapshot(rows=[row]))
        result = fs.browser_import([self.fragment], compile_patterns(surnames=["Dupont", "Bernard"]))
        self.assertEqual(len(result["candidates"]), 1)
        principal = result["hits"]["Dupont"][0]
        self.assertEqual(principal["pid"], "principal")
        self.assertEqual(principal["name"], row["name"])
        self.assertTrue(principal["principal"])
        text_only = result["hits"]["Bernard"][0]
        self.assertIsNone(text_only["pid"])
        self.assertIsNone(text_only["principal"])
        self.assertFalse(result["coverage"]["complete"])

    def test_le_hachage_decrit_les_octets_du_fichier_d_origine(self):
        common.save_json(self.fragment, sample_fragment())
        result = fs.browser_import([self.fragment], [])
        self.assertEqual(result["inputs"], [{"path": str(self.fragment.resolve()),
                                           "sha256": hashlib.sha256(self.fragment.read_bytes()).hexdigest()}])

    def test_configuration_de_recherche_invalide_echoue_avant_l_analyse(self):
        for config in ({"surnames": []}, {"surnames": {"nom": "["}}, {"inconnu": True}):
            with self.subTest(config=config), self.assertRaises(common.SourceError):
                compile_patterns(config)
        with self.assertRaises(common.SourceError):
            compile_patterns(surnames=[r"\p{L}"])

    def test_cli_ecrit_les_correspondances_avec_couverture_partielle(self):
        common.save_json(self.fragment, sample_fragment())
        output = self.directory / "analysis.json"
        result = subprocess.run([sys.executable, str(SCRIPTS / "familysearch.py"), "browser-import", str(self.fragment),
                                 "--surnames", "Martin", "--out", str(output)], capture_output=True, encoding="utf-8")
        self.assertEqual(result.returncode, 0, result.stderr)
        data = common.read_json(output)
        self.assertEqual(len(data["candidates"]), 1)
        self.assertFalse(data["coverage"]["complete"])

    def test_pages_bloquees_et_non_resolues_gardent_des_etats_distincts(self):
        common.save_json(self.fragment, self.snapshot(index_state="blocked", state_evidence="Accès indisponible"))
        result = fs.browser_import([self.fragment], [])
        self.assertEqual(result["coverage"]["blocked_pages"], [IMAGE_URL])
        self.assertEqual(result["coverage"]["unresolved_pages"], [])
        self.assertFalse(result["coverage"]["complete"])

    def test_adresse_non_familysearch_est_refusee(self):
        common.save_json(self.fragment, self.snapshot(url="https://exemple.invalid/x", rows=[]))
        with self.assertRaises(common.SourceError):
            fs.browser_import([self.fragment], [])


if __name__ == "__main__":
    unittest.main()
