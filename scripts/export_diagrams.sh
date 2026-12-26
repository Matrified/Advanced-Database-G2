#!/usr/bin/env bash
# Export every draw.io file to a PNG for the report. Run it again after editing a diagram.
cd "$(dirname "$0")/../diagrams"
for f in *.drawio; do
  "$LOCALAPPDATA/Programs/draw.io/draw.io.exe" --export --format png --scale 3 --border 8 --output "${f%.drawio}.png" "$f"
done
