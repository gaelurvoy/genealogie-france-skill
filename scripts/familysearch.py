#!/usr/bin/env python3
"""Recherche de noms dans des fragments de preuves FamilySearch enregistrés localement."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # `python -I` omet le dossier du script

from familysearch_browser import browser_import
from research_common import configure_utf8_stdio, SourceError, outside_skill, output_json, read_json


def compile_patterns(config=None, surnames=(), beacons=()):
    config = config or {}
    if not isinstance(config, dict) or set(config) - {"_comment", "surnames", "beacons"}:
        raise SourceError("Champs de configuration de recherche inconnus.")
    definitions = []
    for layer, extra in (("surnames", surnames), ("beacons", beacons)):
        values = config.get(layer, {})
        if not isinstance(values, dict):
            raise SourceError(f"{layer} : un objet étiquette → expression est attendu.")
        definitions.extend((layer, label, pattern) for label, pattern in values.items())
        definitions.extend((layer, pattern, pattern) for pattern in extra)
    result, labels = [], set()
    for layer, label, pattern in definitions:
        if not isinstance(label, str) or not label.strip() or label in labels or not isinstance(pattern, str) or not pattern:
            raise SourceError("Étiquette vide ou en double, ou expression incorrecte.")
        labels.add(label)
        try:
            result.append((layer, label, re.compile(pattern, re.IGNORECASE)))
        except re.error as exc:
            raise SourceError(f"Expression régulière Python incorrecte pour l'étiquette {label}.") from exc
    return result


def parser():
    root = argparse.ArgumentParser(allow_abbrev=False, description="FamilySearch : recherche locale par noms et texte dans des fragments d'index enregistrés.")
    commands = root.add_subparsers(dest="command", required=True)
    browser = commands.add_parser("browser-import", allow_abbrev=False, help="Analyser des fragments d'index ciblés enregistrés")
    browser.add_argument("files", nargs="+")
    browser.add_argument("--surnames", nargs="+", default=[])
    browser.add_argument("--beacons", nargs="+", default=[])
    browser.add_argument("--config")
    browser.add_argument("--out", help="JSON hors du dossier du skill ; par défaut, la sortie standard")
    return root


def run(args):
    if args.out:
        outside_skill(args.out)
    config = read_json(args.config) if args.config else {}
    patterns = compile_patterns(config, args.surnames, args.beacons)
    result = browser_import(args.files, patterns)
    output_json(result, args.out)
    return 0


def main(argv=None):
    args = parser().parse_args(argv)
    try:
        return run(args)
    except (SourceError, OSError, ValueError, TypeError, KeyError) as exc:
        message = str(exc) if isinstance(exc, SourceError) else "Fichier d'entrée invalide ou erreur de lecture/écriture locale."
        print("Erreur : " + message, file=sys.stderr)
        return 1


if __name__ == "__main__":
    configure_utf8_stdio()
    raise SystemExit(main())
