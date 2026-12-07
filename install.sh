#!/bin/bash
# Install the Claude Code skill cerberus-in-silico and its reference library.
#
#   bash install.sh          copy the skill into ~/.claude/skills/cerberus-in-silico   (update: git pull && bash install.sh)
#   bash install.sh --link   symlink it instead, so that `git pull` updates it in place
#
# The library goes to $CERBERUS_BOOKS (default ~/.claude/reference_books): the principle cards, the section files of
# the openly licensed works shipped with the repository, and their indexes. Nothing already there is overwritten, so
# cards and documents you added yourself are kept. Other books are downloaded during setup from their official pages.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); MODE=${1:-copy}
SKD=$HOME/.claude/skills; LIB=${CERBERUS_BOOKS:-$HOME/.claude/reference_books}; t=$SKD/cerberus-in-silico
mkdir -p "$SKD"
if [ -L "$t" ]; then rm "$t"; elif [ -d "$t" ]; then mv "$t" "$t.bak.$(date +%Y%m%d%H%M%S)"; echo "existing $t moved to a .bak folder"; fi
if [ "$MODE" = --link ]; then ln -s "$HERE/skills/cerberus-in-silico" "$t"; else cp -R "$HERE/skills/cerberus-in-silico" "$t"; fi
chmod +x "$t"/scripts/*.sh; echo "skill: $t"

mkdir -p "$LIB/pdf" "$LIB/md" "$LIB/cards" "$LIB/index" "$LIB/inbox"
for f in "$HERE"/reference_books/cards/*.md; do [ -e "$LIB/cards/$(basename "$f")" ] || cp "$f" "$LIB/cards/"; done
for f in INDEX.md METHOD_ROUTES.md LIBRARY_GAPS.md; do [ -e "$LIB/$f" ] || cp "$HERE/reference_books/$f" "$LIB/" 2>/dev/null || true; done
[ -e "$LIB/md/NOTICE.md" ] || cp "$HERE/reference_books/md/NOTICE.md" "$LIB/md/" 2>/dev/null || true
for d in "$HERE"/reference_books/md/*/; do [ -d "$d" ] || continue; b=$(basename "$d")
  [ -e "$LIB/md/$b" ] || cp -R "${d%/}" "$LIB/md/"     # no trailing slash: BSD cp (macOS) would copy the contents, not the folder
  [ -e "$LIB/index/$b.md" ] || cp "$HERE/reference_books/index/$b.md" "$LIB/index/" 2>/dev/null || true; done
echo "library: $LIB ($(ls "$LIB/cards" | wc -l | tr -d ' ') principle cards, $(ls -d "$LIB/md"/*/ 2>/dev/null | wc -l | tr -d ' ') works split into sections)"

cat <<EOF2

Installed. Next:
  1. Restart Claude Code and say:  set up cerberus
     It prepares what the skill needs and asks three short questions.
  2. Put your code, your data and, if you have it, your paper in one folder, and say:  run cerberus on <that folder>
EOF2
. "$t/scripts/platform.sh"
case $SYSTEM in
  windows) echo; echo "This computer runs Windows. Support for Windows is experimental: setup will run a one-minute check of the installation.";;
  other)   echo; echo "Note: $(uname -s) is not a supported system (macOS, Linux, and Windows with Git Bash are).";;
esac
