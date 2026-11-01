"""Tests de init_case.py et hash_artifact.py (sans réseau)."""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
EXPECTED = ("case-intake.yaml", "person-register.csv", "artifact-register.csv", "claims-register.csv",
            "relationship-register.csv", "search-log.csv", "final-report.md", "research-state.md")


def run(script, *args):
    return subprocess.run([sys.executable, str(SCRIPTS / script), *map(str, args)],
                          capture_output=True, encoding="utf-8")


class InitCaseTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.case = Path(self.tmp.name) / "mon-cas"

    def test_cree_tous_les_fichiers_et_renseigne_la_demande(self):
        result = run("init_case.py", "--case-dir", self.case,
                     "--research-question", 'Parents de "Jean" Dupont', "--subject-label", "Jean")
        self.assertEqual(result.returncode, 0, result.stderr)
        for name in EXPECTED:
            self.assertTrue((self.case / name).is_file(), name)
        self.assertTrue((self.case / "photos" / "README.md").is_file())
        intake = (self.case / "case-intake.yaml").read_text(encoding="utf-8")
        self.assertIn('case_id: "mon-cas"', intake)
        self.assertIn('research_question: "Parents de \\"Jean\\" Dupont"', intake)

    def test_refuse_d_ecraser_sans_force_puis_accepte_avec_force(self):
        self.assertEqual(run("init_case.py", "--case-dir", self.case, "--research-question", "q").returncode, 0)
        notes = self.case / "notes-perso.txt"
        notes.write_text("à garder", encoding="utf-8")
        again = run("init_case.py", "--case-dir", self.case, "--research-question", "q")
        self.assertEqual(again.returncode, 2)
        self.assertIn("existent déjà", again.stderr)
        forced = run("init_case.py", "--case-dir", self.case, "--research-question", "q2", "--force")
        self.assertEqual(forced.returncode, 0, forced.stderr)
        self.assertEqual(notes.read_text(encoding="utf-8"), "à garder")

    def test_refuse_un_dossier_dans_le_skill(self):
        inside = SCRIPTS.parent / "dossier-de-test-a-ne-pas-creer"
        result = run("init_case.py", "--case-dir", inside, "--research-question", "q")
        self.assertEqual(result.returncode, 2)
        self.assertFalse(inside.exists())

    def test_refuse_un_chemin_qui_est_un_fichier(self):
        target = Path(self.tmp.name) / "fichier"
        target.write_text("x", encoding="utf-8")
        self.assertEqual(run("init_case.py", "--case-dir", target, "--research-question", "q").returncode, 2)


class HashArtifactTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.file = Path(self.tmp.name) / "acte.txt"
        self.file.write_bytes("Naissance à Besançon\n".encode("utf-8"))

    def test_hachage_json_correspond_aux_octets(self):
        result = run("hash_artifact.py", self.file, "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data["sha256"], hashlib.sha256(self.file.read_bytes()).hexdigest())
        self.assertEqual(data["size_bytes"], self.file.stat().st_size)
        self.assertEqual(data["filename"], "acte.txt")

    def test_sortie_texte(self):
        result = run("hash_artifact.py", self.file)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("sha256: ", result.stdout)

    def test_fichier_introuvable_et_dossier_sont_refuses(self):
        missing = run("hash_artifact.py", Path(self.tmp.name) / "absent")
        self.assertEqual(missing.returncode, 2)
        self.assertIn("introuvable", missing.stderr)
        directory = run("hash_artifact.py", self.tmp.name)
        self.assertEqual(directory.returncode, 2)
        self.assertIn("pas un fichier", directory.stderr)


if __name__ == "__main__":
    unittest.main()
