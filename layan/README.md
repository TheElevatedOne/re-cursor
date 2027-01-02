# Layan cursors

> Part of [re-cursor](../README.md). The prebuilt `dist` folders of the upstream are not kept here: take a
> [release](https://github.com/TheElevatedOne/re-cursor/releases) or build with `python tools/build.py layan`.

This is an x-cursor theme inspired by layan gtk theme and
based on [capitaine-cursors](https://github.com/keeferrourke/capitaine-cursors).

## Windows Version
You can get the original Layan Cursors Windows port here - [Layan-Cursors-for-windows](https://github.com/emaxoda/Layan-cursors-for-Windows)

You can get the Layan Cursors bordered version for Windows here - [Layan Bordered White Cursors for Windows](https://github.com/RandomPenguin1778/Layan-White-Cursors-Windows-Port)

## Installation
To install the cursor theme simply copy the compiled theme to your icons
directory. For local user installation:

```
python ../tools/build.py layan --only linux --install
```

For system-wide installation for all users:

```
sudo python ../tools/build.py layan --only linux --install /usr/share/icons
```

Then set the theme with your preferred desktop tools.

## Building from source
You'll find everything you need to build and modify this cursor set in
the `src/` directory. To build the xcursor theme from the SVG source
run:

```
python ../tools/build.py layan
```

This will generate the pixmaps and appropriate aliases.
The freshly compiled cursor theme will be located in `../dist/layan/`

## Preview
![Layan](preview.png)
![Layan](preview-border.png)
![Layan](preview-white.png)
