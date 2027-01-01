#!/bin/sh
# Render the whole book to _book/, as website pages, one Word file and one HTML file, then each chapter to a Word file at the top of its folder.
set -e
cd "$(dirname "$0")"
# The freeze cache checks only each chapter's main file, so it misses edits to the
# section files beside it. Clear a chapter's cache when any of its markdowns is newer.
for d in 0[1-9]-* A[12]-*; do
  f="_freeze/$d/markdowns/$d"
  if [ -f "$f/execute-results/html.json" ] && [ -n "$(find "$d/markdowns" -name '*.qmd' -newer "$f/execute-results/html.json")" ]; then
    rm -rf "$f"
  fi
done
quarto render
cp _book/Remote-Sensing-of-Forest-Carbon-Accounting.docx archive/book.docx
quarto render --profile chapters --to docx
for d in 0[1-9]-* A[12]-*; do
  cp "_chapters/$d/markdowns/$d.docx" "$d/$d.docx"
done
echo "Chapter Word files updated."
