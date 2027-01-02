# Changelog

## 1.0.1

- Vimix, Qogir, Colloid, Layan and Graphite: new cursors `pin` and `person`, also for Windows.
- Vimix, Qogir, Colloid, Layan and Graphite: about 40 more cursor names, so programs that ask for `tcross`, `dnd-ask`,
  `all-resize` and the like get a cursor of the theme.
- Bibata: `pin` and `person` are now in the Linux and hyprcursor themes too, and the names `zoom`, `hand`, `half-busy`,
  `dnd-no-drop`, `size-fdiag` and `size-bdiag` were added.
- Oreo: the names `zoom`, `dnd_no_drop` and `pointer-move` were added.
- Fixed: some cursor names were left out of the Linux themes of 1.0.0 (7 in Oreo, 1 each in Vimix and Qogir).
- One build tool for all themes: `python tools/build.py <theme>`, with `--install` to copy the result into
  `~/.local/share/icons`. The Ruby, shell and yarn scripts of the upstreams are gone.

## 1.0.0

- Seven cursor themes in one place: Bibata, Oreo, Vimix, Qogir, Colloid, Layan and Graphite.
- Every theme is built for Linux (XCursor), hyprcursor and Windows.
- Bibata: new cursors `all-scroll`, `col-resize`, `row-resize`, `cell` and `color-picker`.
- Bibata: new colours Ruby, Emerald, Sapphire, Amethyst and Rose, and all six colours with a black border (`-Dark`).
- Oreo: new cursors `dnd-copy`, `pin`, `person` and the four angle cursors.
- Oreo: new colours amber, brown, cyan, green, indigo and orange, and a Windows build.
