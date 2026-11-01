#!/usr/bin/env python3
"""Audit cross-references and corroboration claims without assigning truth."""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Iterable

REQUIRED_FILES = {
    "artifact-register.csv": {
        "artifact_id",
        "independence_group",
        "directness",
        "originality",
        "related_claim_ids",
        "status",
    },
    "claims-register.csv": {
        "claim_id",
        "artifact_ids",
        "supporting_independence_groups",
        "contradicting_artifact_ids",
        "status",
        "rationale",
    },
    "relationship-register.csv": {
        "relationship_id",
        "person_a_id",
        "person_b_id",
        "claim_ids",
        "supporting_artifact_ids",
        "contradicting_artifact_ids",
        "independence_groups",
        "status",
        "rationale",
    },
    "person-register.csv": {"person_id"},
}

CORROBORATED = {"corroborated", "strongly-corroborated"}
INFORMATION_QUALITIES = {"", "primary", "secondary", "indeterminate"}
VALID_CLAIM_STATUSES = {
    "",
    "hypothesis",
    "single-source",
    "corroborated",
    "strongly-corroborated",
    "contradicted",
    "unresolved",
}


def split_ids(value: str) -> list[str]:
    if not value:
        return []
    normalized = value.replace(",", ";")
    return [part.strip() for part in normalized.split(";") if part.strip()]


def read_csv(path: Path, required: set[str]) -> tuple[list[dict[str, str]], list[str]]:
    errors: list[str] = []
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            if reader.fieldnames is None:
                return [], [f"{path.name} : ligne d'en-tête absente"]
            missing = sorted(required - set(reader.fieldnames))
            if missing:
                errors.append(f"{path.name} : colonnes manquantes : {', '.join(missing)}")
            rows = []
            for row in reader:
                if None in row:
                    # csv.DictReader range les champs en trop sous la clé None : le plus souvent une virgule non guillemetée.
                    errors.append(f"{path.name} : la ligne {reader.line_num} contient plus de champs que l'en-tête (virgule non guillemetée ?)")
                    row.pop(None)
                if any(value is None for value in row.values()):
                    # DictReader remplit les champs manquants avec None : les valeurs ont glissé par rapport à l'en-tête.
                    present = sum(value is not None for value in row.values())
                    errors.append(
                        f"{path.name} : la ligne {reader.line_num} contient moins de champs que l'en-tête "
                        f"({present} sur {len(reader.fieldnames)}) : des valeurs ont pu glisser dans d'autres colonnes"
                    )
                rows.append({k: (v or "").strip() for k, v in row.items()})
            return rows, errors
    except OSError as exc:
        return [], [f"{path.name} : erreur de lecture : {exc}"]


def duplicate_ids(rows: Iterable[dict[str, str]], field: str) -> list[str]:
    ids = [row.get(field, "") for row in rows if row.get(field, "")]
    return sorted(key for key, count in Counter(ids).items() if count > 1)


def artifact_groups(artifact_ids: Iterable[str], artifact_by_id: dict[str, dict[str, str]]) -> set[str]:
    return {
        artifact_by_id[artifact_id]["independence_group"].strip().casefold()
        for artifact_id in artifact_ids
        if artifact_id in artifact_by_id
        and artifact_by_id[artifact_id].get("independence_group", "").strip()
    }


def has_direct_record(artifact_ids: Iterable[str], artifact_by_id: dict[str, dict[str, str]]) -> bool:
    """Un même enregistrement doit être direct et avoir une provenance décrite.

    Une description et une cote non vides vérifient le renseignement des champs,
    pas l'authenticité du document ni la vérité de la conclusion.
    """
    for artifact_id in artifact_ids:
        row = artifact_by_id.get(artifact_id, {})
        provenance = row.get("provenance_level", "").strip().casefold()
        if (
            row.get("directness", "").casefold() == "direct"
            and row.get("originality", "").casefold()
            in {"original", "image-of-original", "official-extract"}
            and provenance not in {"", "unknown", "inconnu", "non établi"}
            and (row.get("source_url_or_path", "").strip() or row.get("archival_reference", "").strip())
        ):
            return True
    return False


def id_prefix(value: str) -> str:
    """Préfixe d'ID sans numéro : 'A-0001' -> 'A-'."""
    return value.rstrip("0123456789")


REPORT_MARKERS = ("[illisible]", "[présumé")
HEADING_RE = re.compile(r"^#{2,6}\s")


def audit_report(
    text: str,
    known_ids: dict[str, set[str]],
    statuses: dict[str, str],
) -> tuple[list[str], dict[str, int]]:
    """Comparer les ID et les statuts du rapport final avec les registres.

    known_ids : préfixe -> ID de ce préfixe dans les registres. Les préfixes
    standard sont vérifiés même si les registres sont vides ; les espaces
    réservés (`A-....`) ne comportent pas de numéro.
    statuses : ID d'affirmation ou de relation -> statut dans le registre.
    """
    errors: list[str] = []
    for prefix, ids in sorted(known_ids.items()):
        pattern = re.compile(rf"(?<![\w-]){re.escape(prefix)}\d+(?!\w)")
        for cited in sorted(set(pattern.findall(text)) - ids):
            errors.append(f"final-report.md : référence à {cited}, absent des registres")

    valid = VALID_CLAIM_STATUSES - {""}
    section_id = ""
    section_checked = False
    for number, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if HEADING_RE.match(stripped):
            words = re.findall(r"[\w-]+", stripped)
            section_id = next((word for word in words if word in statuses), "")
            section_checked = False
            continue
        if stripped.startswith("|"):
            # Ligne de tableau : ID dans la première cellule, statut dans l'une des cellules.
            cells = [cell.strip().strip("`") for cell in stripped.strip("|").split("|")]
            row_id, row_statuses = cells[0], [cell for cell in cells[1:] if cell in valid]
            if row_id in statuses and row_statuses and statuses[row_id] not in row_statuses:
                errors.append(
                    f"final-report.md:{number} : {row_id} — rapport : {row_statuses[0]}, registre : {statuses[row_id] or 'vide'}"
                )
            continue
        # Premier champ de la forme **Statut :** valeur dans la section d'une relation ou d'une affirmation.
        match = re.match(r"^\*\*[^*]+:\*\*\s*`?([\w-]+)`?", stripped)
        if section_id and not section_checked and match and match.group(1) in valid:
            section_checked = True
            if match.group(1) != statuses[section_id]:
                errors.append(
                    f"final-report.md:{number} : {section_id} — rapport : {match.group(1)}, registre : {statuses[section_id] or 'vide'}"
                )

    markers = {marker.strip("[]"): text.count(marker) for marker in REPORT_MARKERS}
    return errors, markers


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Vérifie l'intégrité des registres et les conditions minimales de corroboration."
    )
    parser.add_argument("--case-dir", required=True, help="Dossier du cas")
    parser.add_argument("--json", action="store_true", help="Afficher le résultat en JSON")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Retourner aussi un code non nul en cas d'avertissements",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    case_dir = Path(args.case_dir).expanduser().resolve()
    errors: list[str] = []
    warnings: list[str] = []

    if not case_dir.is_dir():
        print(f"Erreur : dossier du cas introuvable : {case_dir}", file=sys.stderr)
        return 2

    data: dict[str, list[dict[str, str]]] = {}
    for filename, required in REQUIRED_FILES.items():
        path = case_dir / filename
        if not path.is_file():
            errors.append(f"Fichier obligatoire manquant : {filename}")
            data[filename] = []
            continue
        rows, file_errors = read_csv(path, required)
        errors.extend(file_errors)
        data[filename] = rows

    artifacts = data["artifact-register.csv"]
    claims = data["claims-register.csv"]
    relationships = data["relationship-register.csv"]
    persons = data["person-register.csv"]

    for rows, field, label in [
        (artifacts, "artifact_id", "d'artefact"),
        (claims, "claim_id", "d'affirmation"),
        (relationships, "relationship_id", "de relation"),
        (persons, "person_id", "de personne"),
    ]:
        duplicates = duplicate_ids(rows, field)
        if duplicates:
            errors.append(f"ID {label} en double : {', '.join(duplicates)}")
        for index, row in enumerate(rows, start=2):
            if not row.get(field, ""):
                warnings.append(f"{field} : ID vide à la ligne {index}")

    artifact_by_id = {row["artifact_id"]: row for row in artifacts if row.get("artifact_id")}
    claim_by_id = {row["claim_id"]: row for row in claims if row.get("claim_id")}
    person_ids = {row["person_id"] for row in persons if row.get("person_id")}

    for artifact_id, row in artifact_by_id.items():
        if not row.get("independence_group", "").strip():
            warnings.append(f"{artifact_id} : independence_group non renseigné")
        quality = (row.get("information_quality") or "").strip().casefold()
        if quality not in INFORMATION_QUALITIES:
            warnings.append(f"{artifact_id} : information_quality inconnu {quality!r} (primary, secondary ou indeterminate)")
        elif quality == "primary" and (row.get("directness") or "").strip().casefold() == "lead-only":
            warnings.append(f"{artifact_id} : information_quality primary sur une piste non vérifiée (lead-only) ; lire l'original avant de qualifier l'information")
        for person_id in split_ids(row.get("person_ids", "")):
            if person_id not in person_ids:
                errors.append(f"{artifact_id} : person_id inconnu {person_id}")
        for claim_id in split_ids(row.get("related_claim_ids", "")):
            if claim_id not in claim_by_id:
                errors.append(f"{artifact_id} : related claim_id inconnu {claim_id}")

    for claim_id, row in claim_by_id.items():
        status = row.get("status", "")
        if status not in VALID_CLAIM_STATUSES:
            warnings.append(f"{claim_id} : statut inconnu {status!r}")
        for person_id in split_ids(row.get("subject_person_ids", "")):
            if person_id not in person_ids:
                errors.append(f"{claim_id} : subject_person_id inconnu {person_id}")
        referenced = split_ids(row.get("artifact_ids", ""))
        contradictory = split_ids(row.get("contradicting_artifact_ids", ""))
        for artifact_id in referenced + contradictory:
            if artifact_id not in artifact_by_id:
                errors.append(f"{claim_id} : artifact_id inconnu {artifact_id}")

        groups = artifact_groups(referenced, artifact_by_id)
        for group in sorted(set(split_ids(row.get("supporting_independence_groups", "")))):
            if group.casefold() not in groups:
                errors.append(
                    f"{claim_id} : independence_group {group} déclaré, mais aucun des artifact_ids ne s'y rattache"
                )

        if status in CORROBORATED and len(groups) < 2:
            warnings.append(
                f"{claim_id} : statut {status}, mais groupes indépendants trouvés : {len(groups)}"
            )
        if status in CORROBORATED and not row.get("rationale"):
            warnings.append(f"{claim_id} : rationale absent pour {status}")
        if status in CORROBORATED and contradictory:
            warnings.append(
                f"{claim_id} : statut {status}, mais des artefacts contradictoires sont indiqués ; "
                "vérifiez et expliquez si le conflit important est résolu"
            )
        if status == "single-source" and len(groups) > 1:
            warnings.append(
                f"{claim_id} : plusieurs groupes indépendants, mais le statut reste single-source ; vérifiez conflit et exhaustivité"
            )
        if status == "strongly-corroborated" and not has_direct_record(referenced, artifact_by_id):
            warnings.append(
                f"{claim_id} : strongly-corroborated sans aucun enregistrement direct "
                "avec provenance et cote de l'original, de l'image ou de l'extrait officiel"
            )

    for row in relationships:
        relation_id = row.get("relationship_id", "<sans ID>")
        status = row.get("status", "")
        if status not in VALID_CLAIM_STATUSES:
            warnings.append(f"{relation_id} : statut inconnu {status!r}")
        for person_field in ("person_a_id", "person_b_id"):
            person_id = row.get(person_field, "")
            if person_id and person_id not in person_ids:
                errors.append(f"{relation_id} : {person_field} inconnu {person_id}")
        for claim_id in split_ids(row.get("claim_ids", "")):
            if claim_id not in claim_by_id:
                errors.append(f"{relation_id} : claim_id inconnu {claim_id}")
        artifact_refs = split_ids(row.get("supporting_artifact_ids", "")) + split_ids(
            row.get("contradicting_artifact_ids", "")
        )
        for artifact_id in artifact_refs:
            if artifact_id not in artifact_by_id:
                errors.append(f"{relation_id} : artifact_id inconnu {artifact_id}")
        # Un groupe ne compte que s'il s'appuie sur un artefact, directement ou via claim_ids.
        backing_ids = split_ids(row.get("supporting_artifact_ids", ""))
        contradictory = set(split_ids(row.get("contradicting_artifact_ids", "")))
        for claim_id in split_ids(row.get("claim_ids", "")):
            if claim_id in claim_by_id:
                backing_ids += split_ids(claim_by_id[claim_id].get("artifact_ids", ""))
                contradictory.update(split_ids(claim_by_id[claim_id].get("contradicting_artifact_ids", "")))
        groups = artifact_groups(backing_ids, artifact_by_id)
        for group in sorted(set(split_ids(row.get("independence_groups", "")))):
            if group.casefold() not in groups:
                errors.append(
                    f"{relation_id} : independence_group {group} déclaré, mais aucun artefact de la relation ne s'y rattache"
                )
        if status in CORROBORATED:
            if len(groups) < 2:
                warnings.append(
                    f"{relation_id} : statut {row.get('status')}, mais groupes indépendants indiqués : {len(groups)}"
                )
            if not row.get("rationale"):
                warnings.append(f"{relation_id} : rationale absent")
            if contradictory:
                warnings.append(
                    f"{relation_id} : statut {status}, mais des artefacts contradictoires sont indiqués ; "
                    "vérifiez et expliquez si le conflit important est résolu"
                )
        if status == "strongly-corroborated" and not has_direct_record(backing_ids, artifact_by_id):
            warnings.append(
                f"{relation_id} : strongly-corroborated sans aucun enregistrement direct "
                "avec provenance et cote de l'original, de l'image ou de l'extrait officiel"
            )

    # Rapport final : références et statuts doivent correspondre aux registres.
    markers: dict[str, int] = {}
    report = case_dir / "final-report.md"
    if report.is_file():
        known_ids: dict[str, set[str]] = {
            prefix: set() for prefix in ("A-", "C-", "R-", "P-")
        }
        for rows, field in [
            (artifacts, "artifact_id"),
            (claims, "claim_id"),
            (relationships, "relationship_id"),
            (persons, "person_id"),
        ]:
            for row in rows:
                if row.get(field, "") and id_prefix(row[field]) != row[field]:
                    known_ids.setdefault(id_prefix(row[field]), set()).add(row[field])
        statuses = {claim_id: row.get("status", "") for claim_id, row in claim_by_id.items()}
        statuses.update(
            (row["relationship_id"], row.get("status", ""))
            for row in relationships
            if row.get("relationship_id")
        )
        report_text = report.read_text(encoding="utf-8-sig")
        report_errors, markers = audit_report(report_text, known_ids, statuses)
        errors.extend(report_errors)

    # Le journal des recherches est facultatif ; une trouvaille sans artefact donne un avertissement.
    search_rows: list[dict[str, str]] = []
    search_log = case_dir / "search-log.csv"
    if search_log.is_file():
        search_rows, search_errors = read_csv(search_log, {"search_id", "result_status", "artifact_ids"})
        warnings.extend(search_errors)
        for row in search_rows:
            for artifact_id in split_ids(row.get("artifact_ids", "")):
                if artifact_id not in artifact_by_id:
                    warnings.append(
                        f"{row.get('search_id') or '<sans ID>'} : artifact_id inconnu {artifact_id} dans le journal de recherche"
                    )
            if row.get("result_status", "").strip().casefold() == "found" and not row.get(
                "artifact_ids", ""
            ).strip():
                warnings.append(
                    f"{row.get('search_id') or '<sans ID>'} : result_status=found, mais artifact_ids est vide — "
                    "la trouvaille n'est pas enregistrée comme artefact"
                )

    # Synthèse de préparation : ce qui reste ouvert. Ce ne sont pas des erreurs, mais une aide pour décider de remettre ou non le rapport.
    summary = {
        "claims_by_status": dict(Counter(row.get("status", "") or "vide" for row in claims)),
        "relationships_by_status": dict(
            Counter(row.get("status", "") or "vide" for row in relationships)
        ),
        "report_markers": markers,
    }

    result = {
        "case_dir": str(case_dir),
        "counts": {
            "persons": len(persons),
            "artifacts": len(artifacts),
            "claims": len(claims),
            "relationships": len(relationships),
            "searches": len(search_rows),
        },
        "summary": summary,
        "errors": errors,
        "warnings": warnings,
    }

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Dossier vérifié : {case_dir}")
        print(
            "Enregistrements : "
            f"personnes={len(persons)}, artefacts={len(artifacts)}, "
            f"affirmations={len(claims)}, relations={len(relationships)}, recherches={len(search_rows)}"
        )
        open_statuses = ("hypothesis", "single-source", "unresolved", "contradicted", "vide")
        print("\nSYNTHÈSE :")
        for label, key in [("affirmations", "claims_by_status"), ("relations", "relationships_by_status")]:
            counts = summary[key]
            line = ", ".join(f"{status}={counts[status]}" for status in sorted(counts))
            pending = sum(counts.get(status, 0) for status in open_statuses)
            print(f"- {label} : {line or 'aucune'} ; sans corroboration : {pending}")
        if markers:
            print("- dans le rapport : " + ", ".join(f"[{name}]={count}" for name, count in markers.items()))
        if errors:
            print("\nERREURS :")
            for item in errors:
                print(f"- {item}")
        if warnings:
            print("\nAVERTISSEMENTS :")
            for item in warnings:
                print(f"- {item}")
        if not errors and not warnings:
            print("Aucune erreur ni aucun avertissement.")

    if errors:
        return 1
    if warnings and args.strict:
        return 1
    return 0


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from research_common import configure_utf8_stdio

    configure_utf8_stdio()
    raise SystemExit(main())
