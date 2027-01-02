# Bibata cursors

![Made with Claude](https://img.shields.io/badge/CLAUDE-VIBECODED?style=for-the-badge&logo=claude&label=VIBECODED&labelColor=%23333333&color=%23de7356)

Rounded (Modern) and sharp (Original) cursors for Linux, hyprcursor and Windows, left- and right-handed, in 56 variants.

This folder is part of [re-cursor](../README.md). The other themes and the releases are there.

![Bibata cursors in all variants](../previews/bibata.png)

## Variants

The folder is `Bibata-<Shape>-<Colour>`, with `-Dark` for a black border and `-Right` for right-handed, for example
`Bibata-Modern-Ruby-Dark-Right`.

| Part | Choices |
| --- | --- |
| Shape | `Modern` (rounded), `Original` (sharp) |
| Colour | `Classic` (black), `Ice` (white), `Amber`, `Ruby`, `Emerald`, `Sapphire`, `Amethyst`, `Rose` |
| Border | white, or black with `-Dark` (not for `Classic` and `Ice`) |
| Hand | left, or right with `-Right` |

Linux sizes: 16, 20, 22, 24, 28, 32, 40, 48, 56, 64, 72, 80, 88 and 96 px. The Windows zip has each variant three
times, as `-Regular`, `-Large` and `-Extra-Large`.

## Install

Take the files from the [releases](https://github.com/TheElevatedOne/re-cursor/releases): `re-cursor-bibata-<version>-<system>`, each with a `.sha256`.

- **Linux** (`-linux.tar.xz`): unpack it into `~/.local/share/icons` and choose the theme in the settings of your desktop.
- **hyprcursor** (`-hyprcursor.tar.xz`): unpack it into `~/.local/share/icons` too, then set `HYPRCURSOR_THEME` to the
  name of the folder, for example `Bibata-Modern-Ice`.
- **Windows** (`-windows.zip`): unpack it, right-click `install.inf` in the folder of a theme and choose Install. Then
  pick the scheme in the mouse settings.

```sh
mkdir -p ~/.local/share/icons
tar -xf re-cursor-bibata-1.0.1-linux.tar.xz -C ~/.local/share/icons
```

## Build

Run the build tool from the root of the repository. It needs `rsvg-convert`, `xcursorgen`, `ctgen` (clickgen 2.2.5)
and, for hyprcursor, `hyprcursor-util` with `xcur2png`.

```sh
python tools/build.py bibata                            # linux, hyprcursor and windows into dist/bibata/
python tools/build.py bibata --only linux --install     # build and copy to ~/.local/share/icons
python tools/build.py bibata --variant Modern-Ruby         # only the variants with Modern-Ruby in the name
```

## Your own colour

The SVG files use three colours: `#00FF00` for the body, `#0000FF` for the border and `#FF0000` for the background of
the busy wheel. Add a variant to [`render.json`](render.json) that replaces them, and build again.

```json
"Bibata-Modern-Sky": {
  "dir": "svg/modern",
  "out": "bitmaps/Bibata-Modern-Sky",
  "colors": [
    { "match": "#00FF00", "replace": "#03A9F4" },
    { "match": "#0000FF", "replace": "#FFFFFF" },
    { "match": "#FF0000", "replace": "#000000" }
  ]
}
```

## Changed from upstream

- New cursors `all-scroll`, `col-resize`, `row-resize`, `cell` and `color-picker`. Upstream links them to other cursors.
- `pin` and `person` are in the Linux and hyprcursor themes too, not only in Windows.
- New colours Ruby, Emerald, Sapphire, Amethyst and Rose, and all six colours with a black border.
- More cursor names as links: `zoom`, `hand`, `half-busy`, `dnd-no-drop`, `size-fdiag`, `size-bdiag`.
- A build for hyprcursor.
- `cbmp`, yarn and `build.sh` are gone: `tools/build.py` renders the SVG files with `rsvg-convert`.

## Sources

- `svg/groups/`: the SVG files, 256 x 256 units. `svg/modern`, `svg/modern-right`, `svg/original` and
  `svg/original-right` hold links into it, made by `svg/link.py`.
- `render.json`: the variants and their colours.
- `configs/normal/` and `configs/right/`: hotspots, names and links for `ctgen`, one file for Linux (`x.build.toml`) and
  three for the Windows sizes.

## Credits and licence

By Abdulkaiz Khatri ([ful1e5](https://github.com/ful1e5)). Upstream: [Bibata_Cursor](https://github.com/ful1e5/Bibata_Cursor) at `ddb0927`.

Licence: GPL-3.0, see [`LICENSE`](LICENSE). The cursors added here have the same licence.
