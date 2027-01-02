# Graphite cursors

> Part of [re-cursor](../README.md). The prebuilt `dist` folders of the upstream are not kept here: take a
> [release](https://github.com/TheElevatedOne/re-cursor/releases) or build with `python tools/build.py graphite`.

This is an x-cursor theme inspired by [Graphite gtk theme](https://github.com/vinceliuice/Graphite-gtk-theme)

## Installation
To install the cursor theme simply copy the compiled theme to your icons
directory. For local user installation:

```
python ../tools/build.py graphite --only linux --install
```

For system-wide installation for all users:

```
sudo python ../tools/build.py graphite --only linux --install /usr/share/icons
```

Then set the theme with your preferred desktop tools.

## Building from source
You'll find everything you need to build and modify this cursor set in
the `src/` directory. To build the xcursor theme from the SVG source
run:

```
python ../tools/build.py graphite
```

This will generate the pixmaps and appropriate aliases.
The freshly compiled cursor theme will be located in `../dist/graphite/`

## Preview
![normal](preview-normal.png)
![nord](preview-nord.png)
