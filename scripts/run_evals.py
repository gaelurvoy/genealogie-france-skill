#!/usr/bin/env python3
"""Exécute les cas de evals/*.yaml avec la CLI `claude` et juge chaque attente.

Pour chaque cas : un premier appel (lecture seule, dossier du skill comme répertoire de travail)
répond à la demande en appliquant le skill ; un second appel, sans outils, juge chaque attente
(respectée ou non) et renvoie du JSON. Chaque appel consomme des ressources : commencer par
`--only <id>` ou `--limit 3`, ou par `--dry-run` qui n'appelle rien.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # `python -I` omet le dossier du script

from research_common import configure_utf8_stdio, outside_skill, timestamp

ROOT = Path(__file__).resolve().parent.parent
EVALS = ROOT / "evals"
ANSWER_SYSTEM = (
    "Tu appliques le skill décrit dans SKILL.md du répertoire courant : lis ce fichier puis les fichiers "
    "de references/ pertinents avant de répondre. Réponds en français à la demande de l'utilisateur, "
    "comme le ferait le skill. N'écris dans aucun fichier."
)


def load_cases(directory=EVALS):
    import yaml  # PyYAML : requis seulement pour cet exécuteur

    cases = []
    for path in sorted(Path(directory).glob("*.yaml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        for case in data.get("logic_cases", []):
            cases.append({**case, "file": path.name})
    return cases


def select(cases, only=None, file=None, limit=None):
    chosen = [c for c in cases if (not only or c["id"] in only) and (not file or c["file"] == file)]
    return chosen[:limit] if limit else chosen


def judge_prompt(case, answer):
    expected = "\n".join(f"{index}. {text}" for index, text in enumerate(case["expected"], start=1))
    return (
        "Tu es un évaluateur strict. Voici une demande, la réponse d'un assistant, et une liste d'attentes. "
        "Pour chaque attente, dis si la réponse la respecte clairement (true) ou non (false), avec une raison "
        "d'une phrase. Une attente partiellement respectée est false. Réponds UNIQUEMENT par un tableau JSON "
        'd\'objets {"n": <numéro>, "ok": true|false, "why": "<raison>"}, sans autre texte.\n\n'
        f"DEMANDE :\n{case['request']}\n\nRÉPONSE :\n{answer}\n\nATTENTES :\n{expected}\n"
    )


def parse_verdicts(text, count):
    decoder = json.JSONDecoder()
    verdicts = None
    for match in re.finditer(r"\[", text):
        try:
            candidate, _ = decoder.raw_decode(text[match.start():])
        except json.JSONDecodeError:
            continue
        if isinstance(candidate, list) and candidate and all(isinstance(item, dict) and "n" in item for item in candidate):
            verdicts = candidate
            break
    if verdicts is None:
        raise ValueError("Aucun tableau JSON dans la réponse du juge.")
    by_n = {int(item["n"]): item for item in verdicts}
    if set(by_n) != set(range(1, count + 1)):
        raise ValueError(f"Le juge doit évaluer les attentes 1 à {count}.")
    return [{"n": n, "ok": bool(by_n[n]["ok"]), "why": str(by_n[n].get("why", ""))} for n in sorted(by_n)]


def run_claude(prompt, system=None, tools=None, model=None, cwd=None, timeout=600):
    command = ["claude", "-p", prompt, "--output-format", "text"]
    if system:
        command += ["--append-system-prompt", system]
    if model:
        command += ["--model", model]
    command += ["--allowedTools", tools] if tools else ["--allowedTools", ""]
    done = subprocess.run(command, capture_output=True, stdin=subprocess.DEVNULL, encoding="utf-8", cwd=cwd, timeout=timeout)
    if done.returncode != 0:
        raise RuntimeError((done.stderr or done.stdout).strip()[:500] or "échec de la CLI claude")
    return done.stdout.strip()


def evaluate(case, model=None, runner=run_claude):
    answer = runner(case["request"], system=ANSWER_SYSTEM, tools="Read,Glob,Grep", model=model, cwd=str(ROOT))
    verdict_text = runner(judge_prompt(case, answer), model=model)
    verdicts = parse_verdicts(verdict_text, len(case["expected"]))
    return {"id": case["id"], "file": case["file"], "answer": answer, "verdicts": verdicts,
            "passed": all(v["ok"] for v in verdicts)}


def report_markdown(results, errors):
    passed = sum(1 for r in results if r["passed"])
    lines = [f"# Évaluations du {timestamp()}", "", f"{passed}/{len(results)} cas entièrement respectés ; {len(errors)} erreurs d'exécution.", ""]
    for r in results:
        lines.append(f"## {'OK' if r['passed'] else 'ÉCHEC'} : {r['id']} ({r['file']})")
        for v in r["verdicts"]:
            lines.append(f"- {'✔' if v['ok'] else '✘'} attente {v['n']} : {v['why']}")
        lines.append("")
    for item in errors:
        lines += [f"## ERREUR : {item['id']}", f"- {item['error']}", ""]
    return "\n".join(lines)


def parser():
    root = argparse.ArgumentParser(allow_abbrev=False, description="Exécute et juge les cas d'évaluation du skill.")
    root.add_argument("--only", nargs="+", help="Identifiants de cas")
    root.add_argument("--file", help="Nom d'un fichier d'évaluation, par exemple france-specifique.yaml")
    root.add_argument("--limit", type=int, help="Nombre maximal de cas")
    root.add_argument("--model", help="Modèle à utiliser pour les deux appels")
    root.add_argument("--dry-run", action="store_true", help="Lister les cas sans appeler le modèle")
    root.add_argument("--out", help="Rapport Markdown hors du dossier du skill ; le JSON est écrit à côté")
    return root


def main(argv=None):
    args = parser().parse_args(argv)
    try:
        cases = select(load_cases(), args.only, args.file, args.limit)
    except ImportError:
        print("Erreur : PyYAML est nécessaire (pip install pyyaml).", file=sys.stderr)
        return 1
    if not cases:
        print("Erreur : aucun cas ne correspond.", file=sys.stderr)
        return 1
    if args.dry_run:
        for case in cases:
            print(f"{case['file']}\t{case['id']}\t{len(case['expected'])} attentes")
        print(f"{len(cases)} cas ; environ {2 * len(cases)} appels du modèle si exécutés.")
        return 0
    if args.out:
        outside_skill(args.out)
    results, errors = [], []
    for case in cases:
        try:
            results.append(evaluate(case, args.model))
        except (RuntimeError, ValueError, KeyError, json.JSONDecodeError, subprocess.TimeoutExpired) as exc:
            errors.append({"id": case["id"], "error": str(exc)})
        print(f"{case['id']} : {'OK' if results and results[-1]['id'] == case['id'] and results[-1]['passed'] else 'à voir'}", file=sys.stderr)
    text = report_markdown(results, errors)
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
        Path(args.out).with_suffix(".json").write_text(json.dumps({"results": results, "errors": errors}, ensure_ascii=False, indent=2), encoding="utf-8")
    else:
        print(text)
    return 0 if results and all(r["passed"] for r in results) and not errors else 1


if __name__ == "__main__":
    configure_utf8_stdio()
    raise SystemExit(main())
