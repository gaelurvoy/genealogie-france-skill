"""Garde-fou : aucun scan ni image d'acte dans les fichiers versionnés."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXTENSIONS = (".png", ".jpg", ".jpeg", ".tif", ".tiff", ".heic", ".webp", ".pdf")


class ConfidentialiteTests(unittest.TestCase):
    def test_aucune_image_versionnee(self):
        done = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, encoding="utf-8")
        if done.returncode != 0:
            self.skipTest("pas de dépôt git")
        images = [f for f in done.stdout.splitlines() if f.lower().endswith(EXTENSIONS)]
        self.assertEqual(images, [], "Images ou PDF versionnés : retirez-les ou utilisez un dossier hors dépôt.")

    def test_les_exemples_sont_signales_fictifs(self):
        for readme in (ROOT / "exemples").glob("dossier-*/pieces/*.txt"):
            if readme.suffix == ".txt":
                self.assertIn("FICTIVE", readme.read_text(encoding="utf-8").upper(), readme.name)


if __name__ == "__main__":
    unittest.main()
