#!/usr/bin/env python3
"""Recherche locale dans un fichier CSV des personnes décédées de l'Insee déjà téléchargé.

Aucun accès réseau. Le fichier est lu en flux. Les noms de colonnes de l'Insee n'ont pas été
vérifiés ici : le script reconnaît quelques noms courants et accepte un mappage explicite
(`--columns champ=colonne`). Si l'en-tête n'est pas reconnu, il s'arrête et affiche l'en-tête lu.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # `python -I` omet le dossier du script

from research_common import SourceError, configure_utf8_stdio, outside_skill, output_json, timestamp

FIELDS = ("surname", "given_names", "sex", "birth_date", "birth_place_code", "birth_place",
          "death_date", "death_place_code", "death_act_number")
REQUIRED = ("surname", "birth_date")
# Noms de colonnes possibles (comparés après normalisation) ; à confirmer avec le fichier de métadonnées de l'Insee.
CANDIDATES = {
    "surname": ("nom", "nomfamille", "nomdefamille"),
    "given_names": ("prenoms", "prenom"),
    "sex": ("sexe",),
    "birth_date": ("datenaiss", "datenaissance", "datedenaissance"),
    "birth_place_code": ("codelieunaissance", "lieunaiss", "codelieudenaissance", "codecommunenaissance"),
    "birth_place": ("communenaissance", "libellelieunaissance", "lieunaissancelibelle", "commune_naissance"),
    "death_date": ("datedeces", "datedudeces"),
    "death_place_code": ("lieudeces", "codelieudeces", "codelieududeces"),
    "death_act_number": ("numeroacte", "numeroactedeces", "numactedeces", "actedeces"),
}


def normalize(text):
    text = unicodedata.normalize("NFKD", str(text or "")).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]", "", text.casefold())


def name_key(text):
    text = unicodedata.normalize("NFKD", str(text or "")).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z]+", " ", text.casefold()).strip()


def digits(text):
    return re.sub(r"\D", "", str(text or ""))


def resolve_columns(header, overrides):
    by_norm = {normalize(name): name for name in header}
    mapping = {}
    for field in FIELDS:
        if field in overrides:
            if overrides[field] not in header:
                raise SourceError(f"Colonne absente de l'en-tête : {overrides[field]!r}. En-tête lu : {header}")
            mapping[field] = overrides[field]
            continue
        for candidate in CANDIDATES[field]:
            if normalize(candidate) in by_norm:
                mapping[field] = by_norm[normalize(candidate)]
                break
    missing = [field for field in REQUIRED if field not in mapping]
    if missing:
        raise SourceError("Colonnes non reconnues pour : " + ", ".join(missing)
                          + f". En-tête lu : {header}. Utiliser --columns champ=colonne (champs : {', '.join(FIELDS)}).")
    return mapping


def parse_overrides(items):
    overrides = {}
    for item in items:
        field, _, column = item.partition("=")
        if field not in FIELDS or not column:
            raise SourceError(f"--columns attend champ=colonne avec un champ parmi : {', '.join(FIELDS)}.")
        overrides[field] = column
    return overrides


def year_of(value):
    found = digits(value)
    return found[:4] if len(found) >= 4 else ""


def search(files, surname=None, given=None, birth_year=None, birth_date=None, birth_place_code=None,
           death_year=None, overrides=None, limit=200):
    wanted_surname = name_key(surname) if surname else None
    wanted_given = name_key(given) if given else None
    wanted_birth = digits(birth_date) if birth_date else None
    if not any((wanted_surname, wanted_given, birth_year, wanted_birth, birth_place_code, death_year)):
        raise SourceError("Au moins un critère de recherche est nécessaire.")
    matches, scanned, inputs = [], 0, []
    truncated = False
    for path in files:
        path = Path(path)
        if not path.is_file():
            raise SourceError(f"Fichier introuvable : {path}")
        inputs.append(str(path.resolve()))
        with path.open(encoding="utf-8-sig", newline="") as handle:
            sample = handle.readline()
            handle.seek(0)
            delimiter = ";" if sample.count(";") >= sample.count(",") else ","
            reader = csv.reader(handle, delimiter=delimiter)
            header = next(reader, None)
            if not header:
                raise SourceError(f"Fichier vide : {path}")
            mapping = resolve_columns(header, overrides or {})
            index = {field: header.index(column) for field, column in mapping.items()}

            def cell(row, field):
                position = index.get(field)
                return row[position].strip() if position is not None and position < len(row) else ""

            for row in reader:
                scanned += 1
                if wanted_surname and name_key(cell(row, "surname")) != wanted_surname:
                    continue
                if wanted_given:
                    given_names = name_key(cell(row, "given_names")).split()
                    if wanted_given.split()[0] not in given_names:
                        continue
                birth = cell(row, "birth_date")
                if wanted_birth and not digits(birth).startswith(wanted_birth):
                    continue
                if birth_year and year_of(birth) != str(birth_year):
                    continue
                if birth_place_code and cell(row, "birth_place_code") != str(birth_place_code):
                    continue
                if death_year and year_of(cell(row, "death_date")) != str(death_year):
                    continue
                if len(matches) >= limit:
                    truncated = True
                    break
                matches.append({field: cell(row, field) for field in index} | {"source_file": path.name})
            if truncated:
                break
    return {
        "source": "insee-deces-local",
        "searched_at": timestamp(),
        "inputs": inputs,
        "criteria": {"surname": surname, "given": given, "birth_year": birth_year, "birth_date": birth_date,
                     "birth_place_code": birth_place_code, "death_year": death_year},
        "rows_scanned": scanned,
        "matches": matches,
        "coverage": {"complete": False, "truncated": truncated,
                     "note": "Fichier local : couvre seulement les décès enregistrés dans les fichiers fournis ; "
                             "une recherche vide ne prouve ni l'absence de décès ni l'identité d'un homonyme."},
    }


def parser():
    root = argparse.ArgumentParser(allow_abbrev=False, description="Recherche locale dans un fichier CSV de décès de l'Insee.")
    root.add_argument("files", nargs="+", help="Fichier(s) CSV de l'Insee déjà téléchargé(s)")
    root.add_argument("--surname")
    root.add_argument("--given", help="Un prénom, comparé aux prénoms du fichier")
    root.add_argument("--birth-year")
    root.add_argument("--birth-date", help="Date de naissance (AAAAMMJJ ou AAAA-MM-JJ ; un préfixe suffit)")
    root.add_argument("--birth-place-code")
    root.add_argument("--death-year")
    root.add_argument("--columns", nargs="*", default=[], help="Mappage champ=colonne pour un en-tête non reconnu")
    root.add_argument("--limit", type=int, default=200)
    root.add_argument("--out", help="JSON hors du dossier du skill ; par défaut, la sortie standard")
    return root


def main(argv=None):
    args = parser().parse_args(argv)
    try:
        if args.out:
            outside_skill(args.out)
        result = search(args.files, args.surname, args.given, args.birth_year, args.birth_date, args.birth_place_code,
                        args.death_year, parse_overrides(args.columns), args.limit)
        output_json(result, args.out)
        return 0
    except (SourceError, OSError, csv.Error, UnicodeDecodeError) as exc:
        message = str(exc) if isinstance(exc, SourceError) else "Fichier invalide ou erreur de lecture locale."
        print("Erreur : " + message, file=sys.stderr)
        return 1


if __name__ == "__main__":
    configure_utf8_stdio()
    raise SystemExit(main())
