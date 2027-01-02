#!/bin/bash
# A script for preparing binaries of Bibata Cursors, created by Abdulkaiz Khatri.

version="v2.0.6"

error() (
  set -o pipefail
  "$@" 2> >(sed $'s,.*,\e[31m&\e[m,' >&2)
)

get_config_path() {
  local key="${1}"
  local cfg_path="configs"

  if [[ $key == *"Right"* ]]; then
    cfg_path="${cfg_path}/right"
  else
    cfg_path="${cfg_path}/normal"
  fi

  echo $cfg_path
}

with_version() {
  local comment="${1}"
  echo "$comment ($version)."
}

if ! type -p ctgen >/dev/null; then
  error ctgen
  exit 127 # exit program with "command not found" error code
fi

declare -A names
names["Bibata-Modern-Amber"]=$(with_version "Yellowish and rounded edge Bibata")
names["Bibata-Modern-Amber-Right"]=$(with_version "Yellowish and rounded edge right-hand Bibata")
names["Bibata-Modern-Classic"]=$(with_version "Black and rounded edge Bibata")
names["Bibata-Modern-Classic-Right"]=$(with_version "Black and rounded edge right-hand Bibata")
names["Bibata-Modern-Ice"]=$(with_version "White and rounded edge Bibata")
names["Bibata-Modern-Ice-Right"]=$(with_version "White and rounded edge right-hand Bibata")
names["Bibata-Original-Amber"]=$(with_version "Yellowish and sharp edge Bibata")
names["Bibata-Original-Amber-Right"]=$(with_version "Yellowish and sharp edge right-hand Bibata")
names["Bibata-Original-Classic"]=$(with_version "Black and sharp edge Bibata")
names["Bibata-Original-Classic-Right"]=$(with_version "Black and sharp edge right-hand Bibata")
names["Bibata-Original-Ice"]=$(with_version "White and sharp edge Bibata")
names["Bibata-Original-Ice-Right"]=$(with_version "White and sharp edge right-hand Bibata")
names["Bibata-Modern-Ruby"]=$(with_version "Red and rounded edge Bibata")
names["Bibata-Modern-Ruby-Right"]=$(with_version "Red and rounded edge right-hand Bibata")
names["Bibata-Modern-Emerald"]=$(with_version "Green and rounded edge Bibata")
names["Bibata-Modern-Emerald-Right"]=$(with_version "Green and rounded edge right-hand Bibata")
names["Bibata-Modern-Sapphire"]=$(with_version "Blue and rounded edge Bibata")
names["Bibata-Modern-Sapphire-Right"]=$(with_version "Blue and rounded edge right-hand Bibata")
names["Bibata-Modern-Amethyst"]=$(with_version "Violet and rounded edge Bibata")
names["Bibata-Modern-Amethyst-Right"]=$(with_version "Violet and rounded edge right-hand Bibata")
names["Bibata-Modern-Rose"]=$(with_version "Pink and rounded edge Bibata")
names["Bibata-Modern-Rose-Right"]=$(with_version "Pink and rounded edge right-hand Bibata")
names["Bibata-Original-Ruby"]=$(with_version "Red and sharp edge Bibata")
names["Bibata-Original-Ruby-Right"]=$(with_version "Red and sharp edge right-hand Bibata")
names["Bibata-Original-Emerald"]=$(with_version "Green and sharp edge Bibata")
names["Bibata-Original-Emerald-Right"]=$(with_version "Green and sharp edge right-hand Bibata")
names["Bibata-Original-Sapphire"]=$(with_version "Blue and sharp edge Bibata")
names["Bibata-Original-Sapphire-Right"]=$(with_version "Blue and sharp edge right-hand Bibata")
names["Bibata-Original-Amethyst"]=$(with_version "Violet and sharp edge Bibata")
names["Bibata-Original-Amethyst-Right"]=$(with_version "Violet and sharp edge right-hand Bibata")
names["Bibata-Original-Rose"]=$(with_version "Pink and sharp edge Bibata")
names["Bibata-Original-Rose-Right"]=$(with_version "Pink and sharp edge right-hand Bibata")
names["Bibata-Modern-Amber-Dark"]=$(with_version "Yellowish, black border and rounded edge Bibata")
names["Bibata-Modern-Amber-Dark-Right"]=$(with_version "Yellowish, black border and rounded edge right-hand Bibata")
names["Bibata-Modern-Ruby-Dark"]=$(with_version "Red, black border and rounded edge Bibata")
names["Bibata-Modern-Ruby-Dark-Right"]=$(with_version "Red, black border and rounded edge right-hand Bibata")
names["Bibata-Modern-Emerald-Dark"]=$(with_version "Green, black border and rounded edge Bibata")
names["Bibata-Modern-Emerald-Dark-Right"]=$(with_version "Green, black border and rounded edge right-hand Bibata")
names["Bibata-Modern-Sapphire-Dark"]=$(with_version "Blue, black border and rounded edge Bibata")
names["Bibata-Modern-Sapphire-Dark-Right"]=$(with_version "Blue, black border and rounded edge right-hand Bibata")
names["Bibata-Modern-Amethyst-Dark"]=$(with_version "Violet, black border and rounded edge Bibata")
names["Bibata-Modern-Amethyst-Dark-Right"]=$(with_version "Violet, black border and rounded edge right-hand Bibata")
names["Bibata-Modern-Rose-Dark"]=$(with_version "Pink, black border and rounded edge Bibata")
names["Bibata-Modern-Rose-Dark-Right"]=$(with_version "Pink, black border and rounded edge right-hand Bibata")
names["Bibata-Original-Amber-Dark"]=$(with_version "Yellowish, black border and sharp edge Bibata")
names["Bibata-Original-Amber-Dark-Right"]=$(with_version "Yellowish, black border and sharp edge right-hand Bibata")
names["Bibata-Original-Ruby-Dark"]=$(with_version "Red, black border and sharp edge Bibata")
names["Bibata-Original-Ruby-Dark-Right"]=$(with_version "Red, black border and sharp edge right-hand Bibata")
names["Bibata-Original-Emerald-Dark"]=$(with_version "Green, black border and sharp edge Bibata")
names["Bibata-Original-Emerald-Dark-Right"]=$(with_version "Green, black border and sharp edge right-hand Bibata")
names["Bibata-Original-Sapphire-Dark"]=$(with_version "Blue, black border and sharp edge Bibata")
names["Bibata-Original-Sapphire-Dark-Right"]=$(with_version "Blue, black border and sharp edge right-hand Bibata")
names["Bibata-Original-Amethyst-Dark"]=$(with_version "Violet, black border and sharp edge Bibata")
names["Bibata-Original-Amethyst-Dark-Right"]=$(with_version "Violet, black border and sharp edge right-hand Bibata")
names["Bibata-Original-Rose-Dark"]=$(with_version "Pink, black border and sharp edge Bibata")
names["Bibata-Original-Rose-Dark-Right"]=$(with_version "Pink, black border and sharp edge right-hand Bibata")

# Cleanup old builds
rm -rf themes bin

# Building Bibata XCursor binaries
for key in "${!names[@]}"; do
  comment="${names[$key]}"
  cfg_path=$(get_config_path "$key")

  ctgen "$cfg_path/x.build.toml" -p x11 -d "bitmaps/$key" -n "$key" -c "$comment XCursors" &
  PID=$!
  wait $PID
done

# Building Bibata Windows binaries
for key in "${!names[@]}"; do
  comment="${names[$key]}"
  cfg_path=$(get_config_path "$key")

  ctgen "$cfg_path/win_rg.build.toml" -d "bitmaps/$key" -n "$key-Regular" -c "$comment Windows Cursors" &
  ctgen "$cfg_path/win_lg.build.toml" -d "bitmaps/$key" -n "$key-Large" -c "$comment Windows Cursors" &
  ctgen "$cfg_path/win_xl.build.toml" -d "bitmaps/$key" -n "$key-Extra-Large" -c "$comment Windows Cursors" &
  PID=$!
  wait $PID
done

# Compressing Binaries
mkdir -p bin
cd themes || exit

for key in "${!names[@]}"; do
  tar -cJvf "../bin/${key}.tar.xz" "${key}" &
  PID=$!
  wait $PID
done

# Compressing Bibata.tar.xz
cp ../LICENSE .
tar -cJvf "../bin/Bibata.tar.xz" --exclude="*-Windows" . &
PID=$!
wait $PID

# Compressing Bibata-*-Windows
for key in "${!names[@]}"; do
  zip -rv "../bin/${key}-Windows.zip" "${key}-Small-Windows" "${key}-Regular-Windows" "${key}-Large-Windows" "${key}-Extra-Large-Windows" &
  PID=$!
  wait $PID
done

cd ..

# Copying License File for 'bitmaps'
cp LICENSE bitmaps/
zip -rv bin/bitmaps.zip bitmaps
