# Oreo cursors

![Made with Claude](https://img.shields.io/badge/CLAUDE-VIBECODED?style=for-the-badge&logo=claude&label=VIBECODED&labelColor=%23333333&color=%23de7356)

Coloured material cursors with animations for Linux, hyprcursor and Windows, in 25 colours.

This folder is part of [re-cursor](../README.md). The other themes and the releases are there.

![Oreo cursors in all variants](../previews/oreo.png)

## Variants

One theme per colour, in the folder `oreo_<colour>_cursors`:

| Group | Colours |
| --- | --- |
| Upstream | `black`, `blue`, `grey`, `pink`, `purple`, `red`, `teal`, `white` |
| Spark | `spark_dark`, `spark_lite`, `spark_red`, `spark_blue`, `spark_pink`, `spark_orange`, `spark_green`, `spark_purple`, `spark_lime`, `spark_light_pink`, `spark_violet` |
| New here | `amber`, `brown`, `cyan`, `green`, `indigo`, `orange` |

Linux sizes: 32 and 64 px. Windows sizes: 32, 48, 64, 96 and 128 px.

## Install

Take the files from the [releases](https://github.com/TheElevatedOne/re-cursor/releases): `re-cursor-oreo-<version>-<system>`, each with a `.sha256`.

- **Linux** (`-linux.tar.xz`): unpack it into `~/.local/share/icons` and choose the theme in the settings of your desktop.
- **hyprcursor** (`-hyprcursor.tar.xz`): unpack it into `~/.local/share/icons` too, then set `HYPRCURSOR_THEME` to the
  name of the folder, for example `oreo_blue_cursors`.
- **Windows** (`-windows.zip`): unpack it, right-click `install.inf` in the folder of a theme and choose Install. Then
  pick the scheme in the mouse settings.

```sh
mkdir -p ~/.local/share/icons
tar -xf re-cursor-oreo-1.0.1-linux.tar.xz -C ~/.local/share/icons
```

## Build

Run the build tool from the root of the repository. It needs `rsvg-convert`, `xcursorgen`, `ctgen` (clickgen 2.2.5)
and, for hyprcursor, `hyprcursor-util` with `xcur2png`.

```sh
python tools/build.py oreo                            # linux, hyprcursor and windows into dist/oreo/
python tools/build.py oreo --only linux --install     # build and copy to ~/.local/share/icons
python tools/build.py oreo --variant amber               # only the colours with amber in the name
```

## Your own colour

Add a line to [`generator/colours.conf`](generator/colours.conf) and build again. Only the name and the first colour are
needed; the defaults are a white label and a black shadow with opacity 0.3.

```
# Name = Colour LabelColour ShadowColour ShadowOpacity
sky = #03A9F4
mint = #A5D6A7 #1B5E20 #000000 0.2
```

## Changed from upstream

- New cursors `dnd-copy`, `pin`, `person` and the four angle cursors `ul_angle`, `ur_angle`, `ll_angle`, `lr_angle`.
- Six new colours: `amber`, `brown`, `cyan`, `green`, `indigo`, `orange`.
- More cursor names as links, so the theme has every name that CSS, Adwaita and Breeze use.
- Builds for hyprcursor and Windows. Upstream builds only XCursor.
- `convert.rb`, the `Makefile` and the shell scripts are gone: `tools/build.py` makes the themes.

## Sources

- `generator/oreo_base_cursors/*.svg.oreo`: SVG templates, 32 x 32 units, with `{{ background }}`, `{{ label }}`,
  `{{ shadow }}`, `{{ shadowopacity }}` and `{{ opacity }}` in place of the colours.
- `generator/colours.conf`: the colours.
- `src/config/*.cursor`: sizes, hotspots and frames of each cursor, in the format of `xcursorgen`.
- `src/cursorList`: the links, one `name target` per line.
- `win.build.toml`: which cursor becomes which Windows cursor.

## Credits and licence

By Alexey Varfolomeev ([varlesh](https://github.com/varlesh)) and the people in [`AUTHORS`](AUTHORS). Upstream: [oreo-cursors](https://github.com/varlesh/oreo-cursors) at `7483f2d`.

Licence: GPL-2.0, see [`LICENSE`](LICENSE). It has no "or later", so this folder, with the cursors added here, stays GPL-2.0
while the other themes are GPL-3.0.
