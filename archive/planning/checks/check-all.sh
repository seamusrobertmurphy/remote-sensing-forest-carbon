#!/bin/sh
# Runs the deterministic chapter checks over every chapter and appendix listed
# in _quarto.yml, and over every section file each one includes. Exits non-zero
# if a rule fails, if a listed or included file is missing, or if the checker
# returns no total for a file.
#
#   archive/planning/checks/check-all.sh            checks this repository
#   archive/planning/checks/check-all.sh <folder>   checks a copy of it

set -e
here="$(cd "$(dirname "$0")" && pwd)"
cd "${1:-$here/../../..}"

listed=$(awk '/^  chapters:/{f=1;next} /^$/{f=0} f' _quarto.yml \
         | sed 's/^ *- *//' | grep '\.qmd$' \
         | grep -v -e '^index\.qmd$' -e 'references\.qmd$')

files=""
missing=0
for f in $listed; do
  if [ ! -f "$f" ]; then
    echo "MISSING $f, listed in _quarto.yml"
    missing=$((missing + 1))
    continue
  fi
  files="$files $f"
  for inc in $(sed -n 's/.*{{< include \([^ ]*\) >}}.*/\1/p' "$f"); do
    # A path that opens with a slash is read from the top folder, as Quarto reads it
    case "$inc" in
      /*) p="${inc#/}" ;;
      *)  p="$(dirname "$f")/$inc" ;;
    esac
    if [ ! -f "$p" ]; then
      echo "MISSING $p, included by $f"
      missing=$((missing + 1))
      continue
    fi
    # A file several chapters include is checked once
    case " $files " in
      *" $p "*) ;;
      *) files="$files $p" ;;
    esac
  done
done

fails=0
checked=0
for f in $files; do
  out=$(python3 "$here/eval-chapter.py" "$f" 2>&1) || true
  n=$(echo "$out" | sed -n 's/.*TOTAL  \([0-9]*\) failures.*/\1/p')
  if [ -z "$n" ]; then
    printf '%s\n' "$out"
    echo "NO RESULT for $f"
    fails=$((fails + 1))
    continue
  fi
  checked=$((checked + 1))
  if [ "$n" -gt 0 ]; then
    printf '%s\n' "$out" | grep -A3 '\[fail\]' || true
    fails=$((fails + n))
  fi
done

if [ "$missing" -gt 0 ] || [ "$fails" -gt 0 ]; then
  echo "$fails rule failures and $missing missing files across $checked files checked."
  exit 1
fi
echo "All $checked files pass the deterministic checks."
