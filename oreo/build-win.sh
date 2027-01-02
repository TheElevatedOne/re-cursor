#!/usr/bin/env bash

# Oreo cursors for Windows (.cur and .ani), next to build.sh for Linux.
# Needs the themes in src/ (made by generator/convert.rb), inkscape and
# ctgen (https://github.com/ful1e5/clickgen).

set -euo pipefail

SCRIPT_DIR="$(dirname "$0")"

: "${SRC_DIR:="$SCRIPT_DIR"/src}"
: "${OUT_DIR:="$SCRIPT_DIR"/dist}"
: "${BUILD_DIR:="$SCRIPT_DIR"/build}"
: "${CONFIG:="$SCRIPT_DIR"/win.build.toml}"
: "${SIZE:=256}"

for program in inkscape ctgen; do
	if ! command -v "$program" >/dev/null; then
		echo "$program is missing" >&2
		exit 127
	fi
done

found=0
for theme_src_dir in "$SRC_DIR"/*; do
	# skip directory that not contains index.theme file
	[[ -f "$theme_src_dir/index.theme" ]] || continue
	found=1
	theme_name="$(basename "$theme_src_dir")"
	bitmaps_dir="$BUILD_DIR/$theme_name/win"
	mkdir -p "$bitmaps_dir"

	echo "=> Workon '$theme_src_dir' ..."
	for file in "$theme_src_dir"/*.svg; do
		bitmap_file="$bitmaps_dir/$(basename "$file" .svg).png"
		# skip if the PNG file is newer than the SVG file
		[[ "$bitmap_file" -nt "$file" ]] && continue
		printf '%s\0%s\0' "$bitmap_file" "$file"
	done | DBUS_SESSION_BUS_ADDRESS="" xargs -r -0 -n 2 -P "$(nproc)" \
		sh -c 'inkscape -o "$2" -w "$1" -h "$1" "$3" 2>/dev/null' sh "$SIZE"

	ctgen "$CONFIG" -p windows -d "$bitmaps_dir" -o "$OUT_DIR" \
		-n "$theme_name" -c "Oreo ${theme_name#oreo_} Windows Cursors"
done

if [[ "$found" -eq 0 ]]; then
	echo "no themes in $SRC_DIR: run 'ruby generator/convert.rb' first" >&2
	exit 1
fi
