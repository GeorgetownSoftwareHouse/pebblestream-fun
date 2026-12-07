#!/usr/bin/env bash
# Builds one puzzle from its folder:
#   tools/build-day.sh 2026/day-02-some-name
# The folder holds source/story.json (with "slug"), source/pebblescript.json and
# source/model/. The script converts the JSON Notation into the model's
# annotations (official converter), checks the model, then writes the
# deliverables beside source/: <slug>.psosf, <slug>.xlsx, linkedin-carousel.pdf,
# linkedin-post.md, how-to-install-zen.png and README.md, and refreshes the
# repository README. Stops at the first failure.
set -euo pipefail
cd "$(dirname "$0")/.."
DIR=${1%/}
SLUG=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["slug"])' "$DIR/source/story.json")
case "$(basename "$DIR")" in day-[0-9][0-9]-"$SLUG") ;; *) echo "Folder must be named day-NN-$SLUG" >&2; exit 1;; esac
LIB=${PSOSF_LIB:-.psosf-lib}
[ -d "$LIB" ] || git clone -q --depth 1 https://github.com/GeorgetownSoftwareHouse/pebble-stream-psosf.git "$LIB"
TOOLS="$LIB/skills/psosf/scripts"
bb -cp "$LIB/directives/src:$LIB/src" tools/build.clj "$DIR/source/pebblescript.json" "$DIR/source/model"
node "$TOOLS/psosf.mjs" check "$DIR/source/model"
rm -f "$DIR/$SLUG.psosf" "$DIR/$SLUG.xlsx"
node "$TOOLS/psosf.mjs" pack "$DIR/source/model" "$DIR/$SLUG.psosf"
python3 "$TOOLS/psosf_to_xlsx.py" "$DIR/source/model" "$DIR/$SLUG.xlsx"
python3 tools/render.py all "$DIR"
python3 tools/render.py index .
