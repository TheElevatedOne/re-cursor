# Colloid cursors

> Part of [re-cursor](../README.md). The prebuilt `dist` folders of the upstream are not kept here: take a
> [release](https://github.com/TheElevatedOne/re-cursor/releases) or build with `python tools/build.py colloid`.

This is an x-cursor theme inspired by Colloid theme and
based on [capitaine-cursors](https://github.com/keeferrourke/capitaine-cursors).

## Installation
To install the cursor theme simply copy the compiled theme to your icons
directory. For local user installation:

```
python ../tools/build.py colloid --only linux --install
```

For system-wide installation for all users:

```
sudo python ../tools/build.py colloid --only linux --install /usr/share/icons
```

Then set the theme with your preferred desktop tools.

## Building from source

`xorg-xcursorgen` and `inkscape` are required depends

You'll find everything you need to build and modify this cursor set in
the `src/` directory. To build the xcursor theme from the SVG source
run:

```
python ../tools/build.py colloid
```

This will generate the pixmaps and appropriate aliases.
The freshly compiled cursor theme will be located in `../dist/colloid/`

## Preview
![01](preview.png)
