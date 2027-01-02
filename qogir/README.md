# Qogir cursors

![Made with Claude](https://img.shields.io/badge/CLAUDE-VIBECODED?style=for-the-badge&logo=claude&label=VIBECODED&labelColor=%23333333&color=%23de7356)

The cursors of the Qogir icon theme for Linux, hyprcursor and Windows, in dark and white, each also in Ubuntu and Manjaro colours.

This folder is part of [re-cursor](../README.md). The other themes and the releases are there.

![Qogir cursors in all variants](../previews/qogir.png)

## Variants

| Theme folder | Look |
| --- | --- |
| `Qogir-cursors` | dark |
| `Qogir-white-cursors` | white |
| `Qogir-ubuntu-cursors` | dark, orange accent |
| `Qogir-ubuntu-white-cursors` | white, orange accent |
| `Qogir-manjaro-cursors` | dark, green accent |
| `Qogir-manjaro-white-cursors` | white, green accent |

Linux sizes: 18, 24, 32 and 48 px. Windows sizes: 32, 48, 64, 96 and 128 px.

## Install

Take the files from the [releases](https://github.com/TheElevatedOne/re-cursor/releases): `re-cursor-qogir-<version>-<system>`, each with a `.sha256`.

- **Linux** (`-linux.tar.xz`): unpack it into `~/.local/share/icons` and choose the theme in the settings of your desktop.
- **hyprcursor** (`-hyprcursor.tar.xz`): unpack it into `~/.local/share/icons` too, then set `HYPRCURSOR_THEME` to the
  name of the folder, for example `Qogir-cursors`.
- **Windows** (`-windows.zip`): unpack it, right-click `install.inf` in the folder of a theme and choose Install. Then
  pick the scheme in the mouse settings.

```sh
mkdir -p ~/.local/share/icons
tar -xf re-cursor-qogir-1.0.1-linux.tar.xz -C ~/.local/share/icons
```

## Build

Run the build tool from the root of the repository. It needs `rsvg-convert`, `xcursorgen`, `ctgen` (clickgen 2.2.5)
and, for hyprcursor, `hyprcursor-util` with `xcur2png`.

```sh
python tools/build.py qogir                            # linux, hyprcursor and windows into dist/qogir/
python tools/build.py qogir --only linux --install     # build and copy to ~/.local/share/icons
```

## Changed from upstream

- New cursors `pin` and `person`, drawn from the `copy` cursor of each variant.
- About 40 more cursor names as links (`tcross`, `dnd-ask`, `all-resize`, `size-hor` and others), so the theme has every
  name that CSS, Adwaita and Breeze use.
- Builds for hyprcursor and Windows. Upstream builds only XCursor.
- `build.sh`, `install.sh` and the prebuilt `dist` folders are gone: `tools/build.py` makes the themes.

## Sources

- `src/svg*/`: one folder of SVG files per variant, 32 x 32 units.
- `src/config/*.cursor`: sizes, hotspots and frames of each cursor, in the format of `xcursorgen`.
- `src/cursorList`: the links, one `name target` per line.
- `src/scalable/`: the SVG cursors for KDE Plasma from upstream. The build tool does not use them, and they have no
  `pin` and `person`.

## Credits and licence

By [vinceliuice](https://github.com/vinceliuice). Upstream: `src/cursors` of [Qogir-icon-theme](https://github.com/vinceliuice/Qogir-icon-theme) at `c633057b`. [`AUTHORS`](AUTHORS) names its sources.

Licence: GPL-3.0, see [`LICENSE`](LICENSE). The cursors added here have the same licence.
