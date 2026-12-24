#!/usr/bin/env bash
# Export the editable draw.io sources to PNG (2x), SVG and PDF.
# Needs draw.io desktop (portable zip from https://github.com/jgraph/drawio-desktop/releases).
# Set DRAWIO to the draw.io.exe path if it is not in the default temp folder.
set -e
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
DRAWIO="${DRAWIO:-$LOCALAPPDATA/Temp/drawio_win/draw.io.exe}"
OUT="$ROOT/diagrams/exports"
mkdir -p "$OUT"
for name in 01_3nf_erd 02_star_schema 03_etl_workflow 04_rag_architecture; do
  src="$ROOT/diagrams/source/$name.drawio"
  "$DRAWIO" --export --format png --scale 2 --output "$OUT/$name.png" "$src" >/dev/null
  "$DRAWIO" --export --format svg --output "$OUT/$name.svg" "$src" >/dev/null
  "$DRAWIO" --export --format pdf --output "$OUT/$name.pdf" "$src" >/dev/null
  echo "exported $name"
done
# copies used in the report (figures 1, 2, 3 and the RAG architecture figure)
cp "$OUT/01_3nf_erd.png" "$ROOT/report/figures/fig_erd_3nf.png"
cp "$OUT/02_star_schema.png" "$ROOT/report/figures/fig_star_schema.png"
cp "$OUT/03_etl_workflow.png" "$ROOT/report/figures/fig_etl_flow.png"
cp "$OUT/04_rag_architecture.png" "$ROOT/report/figures/fig_rag_architecture.png"
rm -f "$OUT/test_erd.png"
echo "diagram exports done"
