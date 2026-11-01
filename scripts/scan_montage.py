#!/usr/bin/env python3
"""Assemble, à partir de scans de même mise en page, des bandes de survol d'une même colonne.

Dans chaque vue, on découpe la même zone (par exemple la colonne des parents
dans un registre paroissial, ou la ligne « Nom, prénoms et profession du chef
de ménage » dans une feuille de recensement), on la fait pivoter si besoin, on
renforce le contraste et on la légende avec le numéro de la vue. Les bandes
sont réunies en planches de N vues pour parcourir des centaines de vues
rapidement, puis ouvrir les candidats en pleine résolution. Requiert Pillow
(`pip install pillow`).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png", ".tif", ".tiff"}


def frame_number(path: Path) -> int | None:
    match = re.search(r"(\d+)(?!.*\d)", path.stem)
    return int(match.group(1)) if match else None


def select_frames(directory: Path, first: int | None, last: int | None) -> list[Path]:
    frames = []
    for path in sorted(directory.iterdir()):
        if not path.is_file() or path.suffix.lower() not in IMAGE_SUFFIXES:
            continue
        number = frame_number(path)
        if number is None:
            continue
        if first is not None and number < first:
            continue
        if last is not None and number > last:
            continue
        frames.append(path)
    return sorted(frames, key=lambda p: (frame_number(p), p.name))


def parse_box(value: str) -> tuple[float, float, float, float]:
    parts = [float(x) for x in value.split(",")]
    if len(parts) != 4:
        raise argparse.ArgumentTypeError("il faut quatre fractions séparées par des virgules : x0,y0,x1,y1")
    x0, y0, x1, y1 = parts
    if not (0 <= x0 < x1 <= 1 and 0 <= y0 < y1 <= 1):
        raise argparse.ArgumentTypeError("les fractions doivent être dans [0, 1], avec x0 < x1 et y0 < y1")
    return x0, y0, x1, y1


def make_strip(path: Path, box, half: str, rotate: int, width: int, contrast: float):
    from PIL import Image, ImageEnhance, ImageOps

    with Image.open(path) as source:
        image = ImageOps.exif_transpose(source).convert("L")
    w, h = image.size
    if half == "right" or (half == "auto" and w > h):
        image = image.crop((w // 2, 0, w, h))
    elif half == "left":
        image = image.crop((0, 0, w // 2, h))
    if rotate:
        image = image.rotate(rotate, expand=True)
    w, h = image.size
    x0, y0, x1, y1 = box
    pixels = (int(w * x0), int(h * y0), int(w * x1), int(h * y1))
    if pixels[2] <= pixels[0] or pixels[3] <= pixels[1]:
        raise ValueError(f"zone vide après arrondi : {path.name}")
    strip = image.crop(pixels)
    if contrast != 1.0:
        strip = ImageEnhance.Contrast(strip).enhance(contrast)
    height = max(1, round(width * strip.size[1] / strip.size[0]))
    return strip.resize((width, height))


def build_sheets(frames, box, half, rotate, width, contrast, per_sheet, out_dir: Path, prefix: str):
    from PIL import Image, ImageDraw

    if "/" in prefix or "\\" in prefix:
        raise ValueError("--prefix doit être un préfixe de nom, pas un chemin")
    numbers = [frame_number(path) for path in frames]
    if len(numbers) != len(set(numbers)):
        raise ValueError("des numéros de vue se répètent ; choisissez une série à numéros uniques")
    chunks = [frames[start : start + per_sheet] for start in range(0, len(frames), per_sheet)]
    targets = [out_dir / f"{prefix}{frame_number(chunk[0]):04d}-{frame_number(chunk[-1]):04d}.jpg"
               for chunk in chunks]
    for target in targets:
        if target.exists() or target.is_symlink():
            raise FileExistsError(f"le fichier existe déjà, écrasement interdit : {target}")

    label_width = 70
    written = []
    for chunk, target in zip(chunks, targets):
        rows = []
        for path in chunk:
            strip = make_strip(path, box, half, rotate, width, contrast)
            row = Image.new("L", (label_width + width, strip.size[1] + 4), 255)
            row.paste(strip, (label_width, 0))
            ImageDraw.Draw(row).text((4, 4), str(frame_number(path)), fill=0)
            rows.append(row)
        sheet = Image.new("L", (label_width + width, sum(r.size[1] for r in rows)), 255)
        y = 0
        for row in rows:
            sheet.paste(row, (0, y))
            y += row.size[1]
        with target.open("xb") as output:
            sheet.save(output, format="JPEG", quality=82)
        written.append(target)
    return written


def parse_args(argv=None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Assemble des bandes de survol d'une même colonne à partir d'une série de scans.")
    parser.add_argument("directory", help="Dossier des vues ; le numéro de vue est le dernier nombre du nom de fichier")
    parser.add_argument("--out", required=True, help="Dossier des planches (créé si nécessaire)")
    parser.add_argument("--box", type=parse_box, required=True, help="Zone de la colonne en fractions de la vue après rotation : x0,y0,x1,y1")
    parser.add_argument("--first", type=int, help="Premier numéro de vue")
    parser.add_argument("--last", type=int, help="Dernier numéro de vue")
    parser.add_argument("--half", choices=["none", "left", "right", "auto"], default="none",
                        help="Moitié de la double page ; auto prend la moitié droite pour les vues en paysage")
    parser.add_argument("--rotate", type=int, choices=[0, 90, -90, 180], default=0, help="Rotation avant découpe, en degrés")
    parser.add_argument("--per-sheet", type=int, default=12, help="Vues par planche (12 par défaut)")
    parser.add_argument("--width", type=int, default=1000, help="Largeur de la bande en pixels")
    parser.add_argument("--contrast", type=float, default=1.0, help="Renforcement du contraste (1.0 = inchangé)")
    parser.add_argument("--prefix", default="strip-", help="Préfixe des noms de planches")
    return parser.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    try:
        import PIL  # noqa: F401
    except ImportError:
        print("Erreur : Pillow est requis (pip install pillow)", file=sys.stderr)
        return 2
    directory = Path(args.directory).expanduser()
    if not directory.is_dir():
        print(f"Erreur : dossier introuvable : {directory}", file=sys.stderr)
        return 2
    if args.per_sheet < 1 or args.width < 50:
        print("Erreur : --per-sheet doit être ≥ 1 et --width ≥ 50", file=sys.stderr)
        return 2
    frames = select_frames(directory, args.first, args.last)
    if not frames:
        print("Erreur : aucune vue dans la plage donnée", file=sys.stderr)
        return 1
    out_dir = Path(args.out).expanduser()
    out_dir.mkdir(parents=True, exist_ok=True)
    try:
        written = build_sheets(frames, args.box, args.half, args.rotate, args.width, args.contrast,
                               args.per_sheet, out_dir, args.prefix)
    except (OSError, ValueError) as exc:
        print(f"Erreur : {exc}", file=sys.stderr)
        return 2
    for path in written:
        print(path)
    print(f"Vues : {len(frames)} ; planches : {len(written)}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from research_common import configure_utf8_stdio

    configure_utf8_stdio()
    raise SystemExit(main())
