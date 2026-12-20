#!/usr/bin/env bash
# Copy the figures this code makes into the paper's private Overleaf repo.
# Only generated files go one way, from here to the paper; the paper's text
# never comes into this repository.
#
# Usage: ./sync-figures.sh [path to a clone of the paper repo]
# (default: next to this repo; cloned there on first use)
# Then in Overleaf: Menu > GitHub > Pull changes.
set -euo pipefail

PAPER_REPO=git@github.com:DeyoSwed/COMPARISON-OF-LIFE-EXPECTANCY-IN-SWEDEN-UGANDA-AND-POLAND-Group-.git
ROOT="$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
PAPER_DIR="$(realpath -m "${1:-$ROOT/../COMPARISON-OF-LIFE-EXPECTANCY-IN-SWEDEN-UGANDA-AND-POLAND-Group-}")"

# file here : path in the paper repo
FILES=(
  "figures/HEbyCountry.png:images/HEbyCountry.png"
  "figures/LEbyCountry.png:images/LEbyCountry.png"
  "figures/PredPopbyCountry.png:images/PredPopbyCountry.png"
  "figures/gdpByCountry.png:images/gdpByCountry.png"
  "figures/popbyCountry.png:images/popbyCountry.png"
  "figures/prestonCurve.png:images/prestonCurve.png"
)

cd "$ROOT"
[ -d "$PAPER_DIR/.git" ] || git clone -q "$PAPER_REPO" "$PAPER_DIR"
if [ -n "$(git -C "$PAPER_DIR" status --porcelain)" ]; then
  echo "$PAPER_DIR has uncommitted changes; commit or stash them first." >&2
  exit 1
fi
git -C "$PAPER_DIR" pull -q --ff-only   # take in edits pushed from Overleaf first

for pair in "${FILES[@]}"; do
  src="${pair%%:*}"; dst="${pair#*:}"
  mkdir -p "$PAPER_DIR/$(dirname "$dst")"
  cp "$src" "$PAPER_DIR/$dst"
done

git -C "$PAPER_DIR" add -A
if git -C "$PAPER_DIR" diff --cached --quiet; then
  echo "The paper's figures are already up to date."
  exit 0
fi
git -C "$PAPER_DIR" commit -q -m "Update figures from $(basename "$ROOT") $(git rev-parse --short HEAD)"
git -C "$PAPER_DIR" push -q   # never force: that breaks Overleaf's sync
echo "Pushed. In Overleaf: Menu > GitHub > Pull changes."
