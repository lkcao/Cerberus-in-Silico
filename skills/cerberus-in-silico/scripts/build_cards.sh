#!/bin/bash
# Build principle cards ahead of time for the methods in METHOD_ROUTES.md, so that the method reviewer of a later run
# reads a 500-token card instead of three book sections. A one-off cost per library; safe to rerun (methods that
# already have a card are skipped by the sessions). usage: bash build_cards.sh [methods per session=4] [parallel=4]
# Runs lean headless Claude sessions; each reads at most three section files per method and verifies its quotations.
SK=$(cd "$(dirname "$0")/.." && pwd); . "$SK/scripts/agents.sh"
SK=$(winpath "$SK"); export CERBERUS_BOOKS=$(winpath "${CERBERUS_BOOKS:-$HOME/.claude/reference_books}"); L=$CERBERUS_BOOKS; PER=${1:-4}; PAR=${2:-4}
[ -s "$L/METHOD_ROUTES.md" ] || { echo "no library at $L"; exit 1; }
W=$L/cards/.build; mkdir -p "$W"; rm -f "$W"/batch_*.txt
"$PYBIN" - "$L" "$W" "$PER" <<'PY'
import re, sys, os
L, W, per = sys.argv[1], sys.argv[2], int(sys.argv[3])
blocks = re.split(r'\n(?=## )', open(os.path.join(L, 'METHOD_ROUTES.md'), encoding='utf-8').read())[1:]
for i in range(0, len(blocks), per):
    open(os.path.join(W, f'batch_{i // per:02d}.txt'), 'w', encoding='utf-8').write('\n\n'.join(b.strip() for b in blocks[i:i + per]) + '\n')
print(len(blocks), 'methods in', (len(blocks) + per - 1) // per, 'batches')
PY
one() { b=$1; n=$(basename "$b" .txt); [ -e "$W/$n.done" ] && return 0
  cards=$(for c in "$L"/cards/*.md; do [ -e "$c" ] && echo "- $(basename "$c"): $(sed -n 1p "$c") | $(grep -m1 -i '^aliases:' "$c" | cut -c1-140)"; done)
  p="$(sed "s#<SKILL>#$SK#g; s#\$CERBERUS_BOOKS#$L#g" "$SK/prompts/CARDS.md")

## Existing cards
${cards:-none}

## Methods assigned to you (from METHOD_ROUTES.md; file paths are relative to $L/md/)
$(cat "$b")"
  seat_run "$n" "${SEAT_CARDS:-claude}" "$p" "$L/cards" "$W" "$L" && grep -q '"is_error": *false\|"is_error":false' "$W/$n.json" 2>/dev/null && touch "$W/$n.done"
  echo "$(date +%H:%M:%S) $n finished"; }
i=0; for b in "$W"/batch_*.txt; do one "$b" & i=$((i+1)); [ $((i % PAR)) = 0 ] && wait; done; wait
"$PYBIN" "$SK/scripts/booklib.py" verify "$L"/cards/*.md | tail -3; echo "cards: $(ls "$L"/cards/*.md | wc -l)"
