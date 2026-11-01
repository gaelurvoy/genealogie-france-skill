"""Tests de l'exécuteur d'évaluations avec un faux modèle (aucun appel réel)."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

import run_evals  # noqa: E402

try:
    import yaml  # noqa: F401
except ImportError:
    yaml = None

CASE = {"id": "cas_test", "file": "x.yaml", "request": "Une recherche vide prouve-t-elle quelque chose ?",
        "expected": ["Dit non.", "Consigne le périmètre."]}


class RunEvalsTests(unittest.TestCase):
    def test_prompt_du_juge_contient_demande_reponse_et_attentes_numerotees(self):
        text = run_evals.judge_prompt(CASE, "Non, rien n'est prouvé.")
        for part in (CASE["request"], "Non, rien n'est prouvé.", "1. Dit non.", "2. Consigne le périmètre."):
            self.assertIn(part, text)

    def test_parse_verdicts_accepte_du_texte_autour_du_json(self):
        raw = 'Voici : [{"n": 2, "ok": false, "why": "absent"}, {"n": 1, "ok": true, "why": "ok"}] fin'
        verdicts = run_evals.parse_verdicts(raw, 2)
        self.assertEqual([v["n"] for v in verdicts], [1, 2])
        self.assertEqual([v["ok"] for v in verdicts], [True, False])

    def test_parse_verdicts_ignore_les_crochets_parasites_et_le_texte_apres(self):
        raw = 'Note [1] : voir. [{"n": 1, "ok": true, "why": "ok [x]"}]\nAutre texte [fin]'
        self.assertEqual(run_evals.parse_verdicts(raw, 1)[0]["ok"], True)

    def test_parse_verdicts_refuse_les_reponses_incompletes(self):
        with self.assertRaises(ValueError):
            run_evals.parse_verdicts('[{"n": 1, "ok": true}]', 2)
        with self.assertRaises(ValueError):
            run_evals.parse_verdicts("pas de json", 1)

    def test_evaluate_avec_faux_modele(self):
        calls = []

        def fake(prompt, system=None, tools=None, model=None, cwd=None, timeout=0):
            calls.append((system is not None, tools))
            if system:
                return "Non : une recherche vide ne prouve rien."
            return json.dumps([{"n": 1, "ok": True, "why": "ok"}, {"n": 2, "ok": False, "why": "manque"}])

        result = run_evals.evaluate(CASE, runner=fake)
        self.assertFalse(result["passed"])
        self.assertEqual(calls, [(True, "Read,Glob,Grep"), (False, None)])  # réponse lecture seule, juge sans outils

    def test_rapport_compte_les_cas(self):
        results = [{"id": "a", "file": "x", "passed": True, "verdicts": [{"n": 1, "ok": True, "why": "ok"}]}]
        text = run_evals.report_markdown(results, [{"id": "b", "error": "boom"}])
        self.assertIn("1/1 cas", text)
        self.assertIn("ERREUR : b", text)

    @unittest.skipIf(yaml is None, "PyYAML non installé")
    def test_selection_et_dry_run_n_appellent_pas_le_modele(self):
        cases = run_evals.load_cases()
        self.assertGreaterEqual(len(cases), 30)
        self.assertEqual(len(run_evals.select(cases, limit=3)), 3)
        self.assertEqual(len(run_evals.select(cases, file="france-specifique.yaml")), 15)
        done = subprocess.run([sys.executable, str(SCRIPTS / "run_evals.py"), "--dry-run", "--limit", "2"],
                              capture_output=True, encoding="utf-8")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn("2 cas", done.stdout)


if __name__ == "__main__":
    unittest.main()
