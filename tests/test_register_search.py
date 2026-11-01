"""Tests de register_search.py : enregistrement manuel, relance sans doublon, audit du résultat.

Lancement : python3 -m pytest tests  (ou python3 -m unittest discover -s tests)
"""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"

MANUAL_INPUT = {
    "source": "manual",
    "source_or_domain": "archives departementales (exemple fictif)",
    "query": {"nom": "Dupont", "commune": "Exemple-sur-Loire"},
    "captured_at": "2026-11-01T10:00:00+00:00",
    "items": [
        {
            "id": "ex-0001",
            "source_title": "Registre paroissial fictif, baptêmes 1750",
            "archival_reference": "cote fictive 1 E 1/2, vue 12",
            "names_as_written": "Jean Dupont",
        }
    ],
}


def run(script, *args):
    return subprocess.run(
        [sys.executable, str(SCRIPTS / script), *args],
        capture_output=True, encoding="utf-8",
    )


class RegisterSearchCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        root = Path(self._tmp.name)
        self.case = root / "cas-test"
        proc = run("init_case.py", "--case-dir", str(self.case),
                   "--research-question", "Parents de Jean Dupont ?")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.input = root / "recherche.json"
        self.write_input(MANUAL_INPUT)

    def write_input(self, data):
        self.input.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

    def register(self):
        return run("register_search.py", "--case-dir", str(self.case),
                   "--input", str(self.input), "--research-goal", "Test")

    def test_manual_registration_is_lead_only_and_idempotent(self):
        first = self.register()
        self.assertEqual(first.returncode, 0, first.stderr)
        result = json.loads(first.stdout)
        self.assertEqual(result["added_artifacts"], 1)
        self.assertTrue(result["added_search_log"])
        self.assertEqual(result["result_status"], "partial")  # couverture inconnue : jamais présumée complète
        self.assertEqual((result["claims_created"], result["persons_created"], result["relationships_created"]), (0, 0, 0))

        second = json.loads(self.register().stdout)
        self.assertEqual(second["added_artifacts"], 0)
        self.assertFalse(second["added_search_log"])
        self.assertEqual(second["artifact_ids"], result["artifact_ids"])

    def test_registered_artifact_passes_audit_without_errors(self):
        self.assertEqual(self.register().returncode, 0)
        proc = run("audit_evidence.py", "--case-dir", str(self.case), "--json")
        audit = json.loads(proc.stdout)
        self.assertEqual(audit["errors"], [], audit)
        self.assertEqual(audit["counts"]["artifacts"], 1)
        self.assertEqual(audit["counts"]["searches"], 1)
        # le groupe d'indépendance reste à attribuer après vérification : simple avertissement
        self.assertTrue(any("independence_group non renseigné" in w for w in audit["warnings"]), audit["warnings"])

    def test_unknown_source_is_rejected_in_french(self):
        self.write_input({**MANUAL_INPUT, "source": "gwar"})
        proc = self.register()
        self.assertEqual(proc.returncode, 1)
        self.assertIn("Erreur :", proc.stderr)
        self.assertIn("source: manual", proc.stderr)

    def test_manual_item_requires_title(self):
        bad = json.loads(json.dumps(MANUAL_INPUT))
        bad["items"][0]["source_title"] = ""
        self.write_input(bad)
        proc = self.register()
        self.assertEqual(proc.returncode, 1)
        self.assertIn("source_title", proc.stderr)


if __name__ == "__main__":
    unittest.main()
