"""Vérifie que les chemins internes cités dans les fichiers Markdown et YAML existent."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATTERN = re.compile(r"`((?:references|scripts|assets|docs|evals|tests)/[A-Za-z0-9_./\-]+?\.(?:md|py|csv|json|yaml|yml|txt))`")
# Fichiers cités à titre d'exemple ou de produit à créer, absents du dépôt par construction.
ALLOWED_MISSING = set()


class InternalLinksTests(unittest.TestCase):
    def test_chemins_cites_existent(self):
        problems = []
        for path in list(ROOT.glob("*.md")) + list(ROOT.glob("references/**/*.md")) + list(ROOT.glob("docs/*.md")) \
                + list(ROOT.glob("evals/*.yaml")) + list(ROOT.glob("assets/*.md")):
            for match in PATTERN.finditer(path.read_text(encoding="utf-8")):
                target = match.group(1)
                if target in ALLOWED_MISSING or (ROOT / target).exists():
                    continue
                problems.append(f"{path.relative_to(ROOT)} -> {target}")
        self.assertEqual(problems, [], "\n".join(problems))


if __name__ == "__main__":
    unittest.main()
