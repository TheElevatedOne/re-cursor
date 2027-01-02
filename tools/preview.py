#!/usr/bin/env python3
"""Draw the preview pictures of the main README: previews/<theme>.png, one row per variant.

Needs rsvg-convert and magick (ImageMagick).
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402

# one column each: the first drawing that exists
COLUMNS = [
    ["default", "left_ptr"], ["pointer", "hand2"], ["help", "question_arrow"],
    ["progress-01", "left_ptr_watch-01"], ["wait-01"], ["text", "xterm"], ["crosshair"],
    ["fleur", "move"], ["not-allowed", "circle"], ["zoom-in"], ["size_fdiag", "bd_double_arrow"],
]
# themes with many variants show these rows only
ROWS = {
    "bibata": ["Bibata-Modern-Classic", "Bibata-Modern-Ice", "Bibata-Modern-Amber", "Bibata-Modern-Ruby",
               "Bibata-Modern-Sapphire-Dark", "Bibata-Original-Classic", "Bibata-Original-Emerald",
               "Bibata-Original-Rose-Dark"],
    "oreo": ["oreo_blue_cursors", "oreo_spark_red_cursors", "oreo_amber_cursors", "oreo_green_cursors",
             "oreo_indigo_cursors", "oreo_black_cursors", "oreo_white_cursors", "oreo_spark_pink_cursors"],
}


def bibata_rows():
    base = build.ROOT / "bibata"
    for key, spec in json.loads((base / "render.json").read_text()).items():
        files = {f[:-4]: Path(d) / f for d, _, fs in os.walk(base / spec["dir"], followlinks=True)
                 for f in fs if f.endswith(".svg")}
        colours = {c["match"]: c["replace"] for c in spec["colors"]}

        def svg(stem, files=files, colours=colours):
            return build.recolour(files[stem].read_text(), colours)

        yield key, svg


def rows_of(theme):
    rows = bibata_rows() if theme == "bibata" else ((f, svg) for f, _, svg, *_ in build.themes_of(theme, ""))
    rows = dict(rows)
    return [(name, rows[name]) for name in ROWS.get(theme, rows) if name in rows]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("themes", nargs="*", default=build.THEMES, help="themes to draw (default: all)")
    ap.add_argument("--size", type=int, default=56, help="pixels of one cursor (default: 56)")
    ap.add_argument("--background", default="#8c929b", help="colour behind the cursors")
    args = ap.parse_args()
    out = build.ROOT / "previews"
    out.mkdir(exist_ok=True)
    for theme in args.themes:
        with tempfile.TemporaryDirectory() as temp:
            jobs, cells = [], []
            for r, (name, svg) in enumerate(rows_of(theme)):
                for c, stems in enumerate(COLUMNS):
                    for stem in stems:
                        try:
                            text = svg(stem)
                        except (KeyError, FileNotFoundError):
                            continue
                        png = Path(temp) / f"{r:02}-{c:02}.png"
                        jobs.append((text, args.size, png))
                        cells.append(str(png))
                        break
                    else:
                        sys.exit(f"{theme}/{name}: none of {stems} exists")
            build.render(jobs)
            subprocess.run(["magick", "montage", *cells, "-tile", f"{len(COLUMNS)}x", "-geometry", "+10+8",
                            "-background", args.background, str(out / f"{theme}.png")], check=True)
            print(f"{out / (theme + '.png')}: {len(cells) // len(COLUMNS)} rows")


if __name__ == "__main__":
    main()
