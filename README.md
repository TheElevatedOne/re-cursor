# re-cursor

![Made with Claude](https://img.shields.io/badge/CLAUDE-VIBECODED?style=for-the-badge&logo=claude&label=VIBECODED&labelColor=%23333333&color=%23de7356)

Seven cursor themes in one place, each built for Linux (XCursor), hyprcursor and Windows, with the cursors and colours
their upstreams leave out.

| Theme | Folder | Upstream | Licence |
| --- | --- | --- | --- |
| [Bibata](#bibata) | [`bibata/`](bibata) | [ful1e5/Bibata_Cursor](https://github.com/ful1e5/Bibata_Cursor) at `ddb0927` | GPL-3.0, see [`bibata/LICENSE`](bibata/LICENSE) |
| [Oreo](#oreo) | [`oreo/`](oreo) | [varlesh/oreo-cursors](https://github.com/varlesh/oreo-cursors) at `7483f2d` | GPL-2.0, see [`oreo/LICENSE`](oreo/LICENSE) |
| [Vimix](#vimix) | [`vimix/`](vimix) | [vinceliuice/Vimix-cursors](https://github.com/vinceliuice/Vimix-cursors) at `9bc292f` | GPL-3.0, see [`vimix/LICENSE`](vimix/LICENSE) |
| [Qogir](#qogir) | [`qogir/`](qogir) | [vinceliuice/Qogir-icon-theme](https://github.com/vinceliuice/Qogir-icon-theme) at `c633057b` | GPL-3.0, see [`qogir/LICENSE`](qogir/LICENSE) |
| [Colloid](#colloid) | [`colloid/`](colloid) | [vinceliuice/Colloid-icon-theme](https://github.com/vinceliuice/Colloid-icon-theme) at `ceac660` | GPL-3.0, see [`colloid/LICENSE`](colloid/LICENSE) |
| [Layan](#layan) | [`layan/`](layan) | [vinceliuice/Layan-cursors](https://github.com/vinceliuice/Layan-cursors) at `b8c4689` | GPL-3.0, see [`layan/LICENSE`](layan/LICENSE) |
| [Graphite](#graphite) | [`graphite/`](graphite) | [vinceliuice/Graphite-cursors](https://github.com/vinceliuice/Graphite-cursors) at `0249b10` | GPL-3.0, see [`graphite/LICENSE`](graphite/LICENSE) |

## Themes

### Bibata

Rounded (Modern) and sharp (Original) cursors, left- and right-handed. 56 variants: Classic, Ice, Amber and the colours Ruby, Emerald, Sapphire, Amethyst and Rose, each also with a black border (`-Dark`).
More in [`bibata/README.md`](bibata/README.md).

![Bibata cursors](previews/bibata.png)

### Oreo

Coloured material cursors with animations. 25 colours.
More in [`oreo/README.md`](oreo/README.md).

![Oreo cursors](previews/oreo.png)

### Vimix

Material cursors based on capitaine-cursors. Dark and white.
More in [`vimix/README.md`](vimix/README.md).

![Vimix cursors](previews/vimix.png)

### Qogir

The cursors of the Qogir icon theme (`src/cursors`). Dark and white, each also in Ubuntu and Manjaro colours.
More in [`qogir/README.md`](qogir/README.md).

![Qogir cursors](previews/qogir.png)

### Colloid

The cursors of the Colloid icon theme (`cursors`). Light and dark.
More in [`colloid/README.md`](colloid/README.md).

![Colloid cursors](previews/colloid.png)

### Layan

Rounded cursors with a colour gradient. Normal, border and white.
More in [`layan/README.md`](layan/README.md).

![Layan cursors](previews/layan.png)

### Graphite

Dark and light cursors, each also in Nord colours.
More in [`graphite/README.md`](graphite/README.md).

![Graphite cursors](previews/graphite.png)

## Install

Take the files of a theme from the [releases](https://github.com/TheElevatedOne/re-cursor/releases):
`re-cursor-<theme>-<version>-<system>`, each with a `.sha256`.

- **Linux** (`-linux.tar.xz`): unpack it into `~/.local/share/icons` and choose the theme in the settings of your desktop.
- **hyprcursor** (`-hyprcursor.tar.xz`): unpack it into `~/.local/share/icons` too, it fits into the same folders. Then set
  `HYPRCURSOR_THEME` to the name of the folder.
- **Windows** (`-windows.zip`): unpack it, right-click `install.inf` in the folder of a theme and choose Install. Then pick
  the scheme in the mouse settings.

```sh
mkdir -p ~/.local/share/icons
tar -xf re-cursor-vimix-1.0.0-linux.tar.xz -C ~/.local/share/icons
```

## Build

`tools/build.py` builds one theme for all three systems into `dist/<theme>/`. It is the one generator for all themes,
in Python, in place of the Ruby, shell and yarn scripts of the upstreams. It needs `rsvg-convert`, `xcursorgen`,
`ctgen` (clickgen 2.2.5) and, for hyprcursor, `hyprcursor-util` with `xcur2png`.

```sh
python tools/build.py vimix                  # linux, hyprcursor and windows
python tools/build.py oreo --only linux      # one system
python tools/build.py layan --install        # and copy to ~/.local/share/icons
python tools/build.py bibata --variant Ruby  # only the variants with Ruby in the name
python tools/preview.py                      # the pictures on this page
```

The workflow in [`.github/workflows/build.yml`](.github/workflows/build.yml) builds every theme on each push and
publishes a release on a tag.

## What is new here

- Bibata: the cursors `all-scroll`, `col-resize`, `row-resize`, `cell` and `color-picker`, five new colours, and a
  black border for all six colours.
- Oreo: the cursors `dnd-copy`, `pin`, `person` and the four angle cursors, six new colours, and a Windows build.
- Every theme has every cursor name that CSS, Adwaita and Breeze use.
- Vimix, Qogir, Colloid, Layan and Graphite: the cursors `pin` and `person`, 35 more cursor names as links, and builds
  for hyprcursor and Windows.

## Credits

- Bibata cursors by Abdulkaiz Khatri (ful1e5).
- Oreo cursors by Alexey Varfolomeev (varlesh) and the people named in [`oreo/AUTHORS`](oreo/AUTHORS).
- Vimix, Qogir, Colloid, Layan and Graphite cursors by vinceliuice. Qogir names its sources in
  [`qogir/AUTHORS`](qogir/AUTHORS).

## Licence

Each theme stays under the licence of its upstream, and so do the cursors added to it here. Oreo is GPL-2.0, the others
are GPL-3.0. Everything else in this repository is under GPL-3.0, see [`LICENSE`](LICENSE).
