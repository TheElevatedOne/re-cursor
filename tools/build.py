#!/usr/bin/env python3
"""Build the cursor themes of re-cursor for Linux (XCursor), hyprcursor and Windows.

It replaces the generators of the upstreams (Ruby, shell, yarn).
Needs rsvg-convert, xcursorgen, ctgen (clickgen 2.2.5) and, for hyprcursor,
hyprcursor-util with xcur2png. The result lies in <out>/<theme>/{linux,hyprcursor,windows}.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# folder, name, folder of the SVGs, colours to replace
QOGIR_UBUNTU = {"#5294e2": "#fb8441"}
QOGIR_MANJARO = {"#5294e2": "#2eb398"}
VARIANTS = {
    "vimix": [
        ("Vimix-cursors", "Vimix Cursors", "svg", {}),
        ("Vimix-white-cursors", "Vimix Cursors - White", "svg-white", {}),
    ],
    "qogir": [
        ("Qogir-cursors", "Qogir Cursors", "svg", {}),
        ("Qogir-white-cursors", "Qogir-white Cursors", "svg-Dark", {}),
        ("Qogir-ubuntu-cursors", "Qogir-ubuntu Cursors", "svg", QOGIR_UBUNTU),
        ("Qogir-ubuntu-white-cursors", "Qogir-ubuntu-white Cursors", "svg-Dark", QOGIR_UBUNTU),
        ("Qogir-manjaro-cursors", "Qogir-manjaro Cursors", "svg", QOGIR_MANJARO),
        ("Qogir-manjaro-white-cursors", "Qogir-manjaro-white Cursors", "svg-Dark", QOGIR_MANJARO),
    ],
    "colloid": [
        ("Colloid-cursors", "Colloid Cursors", "svg", {}),
        ("Colloid-dark-cursors", "Colloid-dark Cursors", "svg-white", {}),
    ],
    "layan": [
        ("Layan-cursors", "Layan Cursors", "svg", {}),
        ("Layan-border-cursors", "Layan-border Cursors", "svg-border", {}),
        ("Layan-white-cursors", "Layan-white Cursors", "svg-white", {}),
    ],
    "graphite": [
        ("Graphite-light-cursors", "Graphite light Cursors", "svg-light", {}),
        ("Graphite-dark-cursors", "Graphite dark Cursors", "svg-dark", {}),
        ("Graphite-light-nord-cursors", "Graphite light nord Cursors", "svg-light-nord", {}),
        ("Graphite-dark-nord-cursors", "Graphite dark nord Cursors", "svg-dark-nord", {}),
    ],
}
THEMES = ["bibata", "oreo", *VARIANTS]

# Windows role: names of the cursor to take, the first that exists
WIN_ROLES = {
    "Pointer": ["default", "left_ptr"],
    "Help": ["help"],
    "Work": ["progress"],
    "Busy": ["wait"],
    "Cross": ["crosshair"],
    "Text": ["text"],
    "Handwriting": ["pencil"],
    "Unavailable": ["not-allowed"],
    "Vert": ["size_ver"],
    "Horz": ["size_hor"],
    "Dgn1": ["size_fdiag"],
    "Dgn2": ["size_bdiag"],
    "Move": ["fleur"],
    "Alternate": ["up-arrow"],
    "Link": ["pointer"],
    "Pan": ["all-scroll"],
    "Grabbing": ["dnd-move"],
    "Zoom-in": ["zoom-in"],
    "Zoom-out": ["zoom-out"],
    "Pin": ["pin"],
    "Person": ["person"],
}
FOLDER_PX = {"x1": 32, "x1_25": 40, "x1_5": 48, "x2": 64}


def run(cmd):
    """Run a program, show its output only when it fails."""
    done = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, check=False)
    if done.returncode:
        sys.exit(f"{cmd[0]} failed ({done.returncode}): {' '.join(map(str, cmd))}\n{done.stdout}{done.stderr}")


def tool(name):
    """Path of a program, also from the project's .venv."""
    found = shutil.which(name)
    local = ROOT / ".venv" / "bin" / name
    if not found and local.exists():
        found = str(local)
    if not found:
        sys.exit(f"{name} is missing")
    return found


def render(jobs):
    """jobs: (text of the SVG, pixels, PNG to write). PNGs that exist are kept."""
    rsvg = tool("rsvg-convert")

    def one(job):
        text, px, out = job
        if out.exists():
            return
        out.parent.mkdir(parents=True, exist_ok=True)
        part = out.with_name(out.name + ".part")
        done = subprocess.run([rsvg, "-w", str(px), "-h", str(px), "-o", str(part)],
                              input=text.encode(), capture_output=True, check=False)
        if done.returncode:
            raise RuntimeError(f"rsvg-convert failed for {out}: {done.stderr.decode()}")
        part.rename(out)

    with ThreadPoolExecutor(os.cpu_count()) as pool:
        list(pool.map(one, jobs))


def recolour(text, colours):
    """Replace all colours in one pass, whatever their case."""
    if not colours:
        return text
    table = {k.lower(): v for k, v in colours.items()}
    return re.sub("|".join(map(re.escape, table)), lambda m: table[m.group(0).lower()], text, flags=re.I)


def parse_png(rel):
    """'x2/wait-01.png' or 'wait-01_64.png' -> ('wait-01', 64)."""
    path = Path(rel)
    if path.parent.name:
        folder = path.parent.name
        return path.stem, FOLDER_PX.get(folder) or int(folder.split("x")[0])
    stem, _, px = path.stem.rpartition("_")
    return stem, int(px)


def config_lines(cfg):
    """Lines of a xcursorgen file as (png, x, y, delay in ms or 0)."""
    for line in cfg.read_text().splitlines():
        p = line.split()
        if len(p) >= 4:
            yield p[3], int(p[1]), int(p[2]), int(p[4]) if len(p) > 4 else 0


def add_licence(theme, folder):
    for name in ("LICENSE", "COPYING"):
        if (ROOT / theme / name).exists():
            shutil.copy(ROOT / theme / name, folder / "LICENSE")
            return


def build_xcursor(out, name, svg, config_dir, links, tmp):
    """One XCursor theme from xcursorgen files. svg(stem) gives the text of a drawing."""
    jobs = {}
    for cfg in sorted(config_dir.glob("*.cursor")):
        for rel, *_ in config_lines(cfg):
            stem, px = parse_png(rel)
            jobs[rel] = (svg(stem), px, tmp / rel)
    render(jobs.values())
    cursors = out / "cursors"
    cursors.mkdir(parents=True, exist_ok=True)
    for cfg in sorted(config_dir.glob("*.cursor")):
        run([tool("xcursorgen"), "-p", tmp, cfg, cursors / cfg.name.removesuffix(".cursor")])
    pairs = [p for p in (line.split() for line in links.read_text().splitlines()) if len(p) == 2]
    made = True
    while made:  # a link may point to a link that comes later in the list
        made = False
        for link, target in pairs:
            if not (cursors / link).exists() and (cursors / target).exists():
                os.symlink(target, cursors / link)
                made = True
    (out / "index.theme").write_text(f"[Icon Theme]\nName={name}\n")
    (out / "cursor.theme").write_text(f"[Icon Theme]\nName={name}\nInherits={out.name}\n")


def build_windows(out, name, svg, config_dir, tmp, website):
    """One Windows theme: a ctgen file made from the xcursorgen files, bitmaps of 256 pixels."""
    toml = [f"[theme]\nname = '{name}'\ncomment = '{name}'\nwebsite = '{website}'\n",
            "[config]\nbitmaps_dir = ''\nout_dir = 'dist'\nplatforms = 'windows'\n",
            "[cursors.fallback_settings]\nwin_sizes = [32, 48, 64, 96, 128]\n"
            "x_hotspot = 128\ny_hotspot = 128\nwin_delay = 2\n"]
    jobs = []
    for role, names in WIN_ROLES.items():
        cfg = next((config_dir / f"{n}.cursor" for n in names if (config_dir / f"{n}.cursor").exists()), None)
        if not cfg:
            continue
        lines = [(parse_png(rel), x, y, delay) for rel, x, y, delay in config_lines(cfg)]
        top = max(px for (_, px), *_ in lines)
        frames = [line for line in lines if line[0][1] == top]
        (_, _), x, y, delay = frames[0]
        many = len(frames) > 1
        for i, ((stem, _), *_) in enumerate(frames, 1):
            jobs.append((svg(stem), 256, tmp / (f"{role}-{i:02}.png" if many else f"{role}.png")))
        png = f"{role}-*.png" if many else f"{role}.png"
        entry = (f"[cursors.{role}]\npng = '{png}'\nx_hotspot = {round(x * 256 / top)}\n"
                 f"y_hotspot = {round(y * 256 / top)}\nwin_name = '{role}'\n")
        if many and delay:
            entry += f"win_delay = {max(1, round(delay * 60 / 1000))}\n"
        toml.append(entry)
    render(jobs)
    cfg_file = tmp / "win.build.toml"
    cfg_file.write_text("\n".join(toml))
    ctgen_windows(cfg_file, tmp, out, name)


def ctgen_windows(cfg_file, bitmaps, out, comment):
    """ctgen writes <name>-Windows: build beside the target, then give it its name."""
    out.parent.mkdir(parents=True, exist_ok=True)
    run([tool("ctgen"), cfg_file, "-p", "windows", "-d", bitmaps, "-o", out.parent, "-n", out.name, "-c", comment])
    out.parent.joinpath(out.name + "-Windows").rename(out)


def oreo_colours():
    """colours.conf as name -> placeholders, read the way generator/convert.rb reads it."""
    colour = re.compile(r"#[0-9a-fA-F]{3,8}$")
    for line in (ROOT / "oreo/generator/colours.conf").read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        name, rest = (s.strip() for s in line.split("=", 1))
        p = rest.split()
        numbers = [t for t in p if re.fullmatch(r"\d+(\.\d+)?", t)]
        yield name, {
            "background": p[0],
            "label": p[1] if len(p) > 1 and colour.match(p[1]) else "#fff",
            "shadow": p[2] if len(p) > 2 and colour.match(p[2]) else "#000",
            "shadowopacity": numbers[-1] if numbers else "0.3",
            "opacity": "1",
        }


def themes_of(theme, want):
    """(folder, name, svg function, config folder, links file, website, Windows file or None)."""
    base = ROOT / theme
    if theme == "oreo":
        templates = base / "generator/oreo_base_cursors"
        for colour, values in oreo_colours():
            folder = f"oreo_{colour}_cursors"
            if want and want not in folder:
                continue

            def svg(stem, values=values):
                text = (templates / f"{stem}.svg.oreo").read_text()
                return re.sub(r"\{\{ (\w+) \}\}", lambda m: values[m.group(1).lower()], text)

            name = "Oreo " + " ".join(w.capitalize() for w in colour.split("_")) + " Cursors"
            yield folder, name, svg, base / "src/config", base / "src/cursorList", \
                "https://github.com/varlesh/oreo-cursors", base / "win.build.toml"
        return
    for folder, name, svg_dir, colours in VARIANTS[theme]:
        if want and want not in folder:
            continue

        def svg(stem, svg_dir=svg_dir, colours=colours):
            return recolour((base / "src" / svg_dir / f"{stem}.svg").read_text(), colours)

        yield folder, name, svg, base / "src/config", base / "src/cursorList", \
            "https://github.com/vinceliuice", None


def build_simple(theme, out, kinds, want, tmp):
    """Oreo and the themes of vinceliuice: xcursorgen files plus one folder of SVGs."""
    for folder, name, svg, config_dir, links, website, win_cfg in themes_of(theme, want):
        print(f"{theme}: {folder}", flush=True)
        if "linux" in kinds and not (out / "linux" / folder).exists():
            part = out / "linux" / (folder + ".part")
            shutil.rmtree(part, ignore_errors=True)
            build_xcursor(part, name, svg, config_dir, links, tmp / folder / "x")
            (part / "cursor.theme").write_text(f"[Icon Theme]\nName={name}\nInherits={folder}\n")
            part.rename(out / "linux" / folder)
        if "windows" in kinds and not (out / "windows" / folder).exists():
            bitmaps = tmp / folder / "win"
            if win_cfg:
                stems = [p.name.removesuffix(".svg.oreo") for p in sorted(config_dir.parent.parent.glob(
                    "generator/oreo_base_cursors/*.svg.oreo"))]
                render([(svg(s), 256, bitmaps / f"{s}.png") for s in stems])
                ctgen_windows(win_cfg, bitmaps, out / "windows" / folder, name)
            else:
                build_windows(out / "windows" / folder, name, svg, config_dir, bitmaps, website)


def build_bibata(out, kinds, want, tmp):
    base = ROOT / "bibata"
    for key, spec in json.loads((base / "render.json").read_text()).items():
        if want and want not in key:
            continue
        print(f"bibata: {key}", flush=True)
        colours = {c["match"]: c["replace"] for c in spec["colors"]}
        bitmaps = tmp / key
        jobs = []
        for folder, _, files in os.walk(base / spec["dir"], followlinks=True):
            for f in files:
                if f.endswith(".svg"):
                    text = recolour((Path(folder) / f).read_text(), colours)
                    jobs.append((text, 256, bitmaps / (f[:-4] + ".png")))
        render(jobs)
        cfg = base / "configs" / ("right" if "Right" in key else "normal")
        if "linux" in kinds and not (out / "linux" / key).exists():
            (out / "linux").mkdir(parents=True, exist_ok=True)
            run([tool("ctgen"), cfg / "x.build.toml", "-p", "x11", "-d", bitmaps, "-o", out / "linux",
                 "-n", key, "-c", "Bibata cursors"])
        if "windows" in kinds:
            for size, label in (("rg", "Regular"), ("lg", "Large"), ("xl", "Extra-Large")):
                target = out / "windows" / f"{key}-{label}"
                if not target.exists():
                    ctgen_windows(cfg / f"win_{size}.build.toml", bitmaps, target, "Bibata cursors")


def build_hyprcursor(out, tmp):
    """Each built XCursor theme becomes a hyprcursor theme."""
    util = tool("hyprcursor-util")
    for theme in sorted(p for p in (out / "linux").iterdir() if (p / "cursors").is_dir()):
        target = out / "hyprcursor" / theme.name
        if target.exists():
            continue
        print(f"hyprcursor: {theme.name}", flush=True)
        work = tmp / "hypr" / theme.name
        shutil.rmtree(work, ignore_errors=True)
        (work / "made").mkdir(parents=True)
        run([util, "--extract", theme, "--output", work])
        extracted = next(p for p in work.iterdir() if p.name != "made")
        for manifest in extracted.glob("manifest.*"):
            text = re.sub(r"(?m)^name\s*=.*$", f"name = {theme.name}", manifest.read_text())
            manifest.write_text(text)
        run([util, "--create", extracted, "--output", work / "made"])
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(next((work / "made").iterdir()), target)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("theme", choices=THEMES, help="the theme folder to build")
    ap.add_argument("--out", type=Path, default=ROOT / "dist", help="where the result goes (default: dist)")
    ap.add_argument("--only", default="linux,hyprcursor,windows",
                    help="what to build, separated by commas (default: linux,hyprcursor,windows)")
    ap.add_argument("--variant", default="", help="build only the variants whose folder name contains this")
    ap.add_argument("--install", type=Path, nargs="?", const=Path.home() / ".local/share/icons", metavar="DIR",
                    help="copy the Linux and hyprcursor themes to DIR (default: ~/.local/share/icons)")
    ap.add_argument("--work", type=Path, help="folder for the bitmaps; kept, so a stopped build goes on")
    args = ap.parse_args()
    kinds = set(args.only.split(","))
    if unknown := kinds - {"linux", "hyprcursor", "windows"}:
        ap.error(f"unknown in --only: {', '.join(sorted(unknown))}")
    out = args.out.resolve() / args.theme
    with tempfile.TemporaryDirectory() as temp:
        tmp = args.work.resolve() if args.work else Path(temp)
        if args.theme == "bibata":
            build_bibata(out, kinds, args.variant, tmp)
        else:
            build_simple(args.theme, out, kinds, args.variant, tmp)
        if "hyprcursor" in kinds:
            build_hyprcursor(out, tmp)
    for kind in kinds:
        if (out / kind).is_dir():
            add_licence(args.theme, out / kind)
            print(f"{kind}: {sum(1 for p in (out / kind).iterdir() if p.is_dir())} themes in {out / kind}")
    if args.install:
        for kind in ("linux", "hyprcursor"):
            for theme in (p for p in (out / kind).iterdir() if p.is_dir()) if (out / kind).is_dir() else ():
                shutil.copytree(theme, args.install / theme.name, symlinks=True, dirs_exist_ok=True)
        print(f"installed to {args.install}")


if __name__ == "__main__":
    main()
