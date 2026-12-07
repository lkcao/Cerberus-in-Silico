#!/bin/bash
# Self-test: run the pipeline on seeded examples and score the result. Reviewers both pass defective work and fail
# sound work, and agreement between reviewers says little about whether they are right: the way to know what this
# pipeline catches on your machine, with your models, is to plant known defects and count, and to hand it sound code
# and count what it raises anyway.
#   usage: bash selftest.sh [python|r|stata|clean|all|check] [-m full|lite] [OUT_DIR]        default: python
#   python, r, stata   five planted defects each: recall per reviewer, and defects still in the certified code
#   clean              sound code, no planted defect: every finding raised and every line changed is a false alarm
#   check              about a minute, no AI and no subscription used: a stand-in agent with fixed answers takes every
#                      seat, so the run shows only whether the pipeline works on this computer. Use it after installing,
#                      and on Windows before the first real run.
# One example is one full run (about 20 minutes for a seeded example in full mode, about 5 for the sound one); "all" is four. Run it after setup, and again after
# changing models, seats or mode. The score matches keywords in findings and patterns in the corrected code: read it
# as an indication, and look at the findings themselves (run/review/findings_*.md) before trusting it.
SK=$(cd "$(dirname "$0")/.." && pwd); WHAT=python; MODE=(); OUT=
while [ $# -gt 0 ]; do case "$1" in
  python|r|stata|clean|all|check) WHAT=$1;; -m) MODE=(-m "$2"); shift;; -h|--help) sed -n '2,14p' "$0"; exit 0;; *) OUT=$1;; esac; shift; done
. "$SK/scripts/platform.sh"                                # base_python, venv_python
VENV=${CERBERUS_VENV:-$HOME/.claude/cerberus_venv}
PYBIN=${CERBERUS_PY:-$(venv_python "$VENV" || base_python || echo python3)}
OUT=${OUT:-$PWD/cerberus_selftest_$(date +%m%d_%H%M)}
has() { command -v "$1" >/dev/null 2>&1; }
stata_bin() { has stata-mp || has stata-se || has stata || ls /Applications/Stata*/Stata*.app/Contents/MacOS/stata* "/c/Program Files"/Stata*/Stata*-64.exe >/dev/null 2>&1; }
# the Python examples need pandas, scipy and scikit-learn in the interpreter that runs the code under review
py_for_examples() { for p in "${CERT_PYTHON:-}" "$(base_python)" "$(venv_python "$VENV")"; do [ -n "$p" ] && "$p" -c 'import pandas, scipy, sklearn' 2>/dev/null && { echo "$p"; return; }; done; }
one() {
  local ex=$1 src run="$OUT/$1"; mkdir -p "$run/in"
  case $ex in python|clean) src=analysis.py;; r) src=analysis.R;; stata) src=analysis.do;; esac
  case $ex in
    python|clean) local p; p=$(py_for_examples); [ -n "$p" ] || { echo "SKIPPED $ex: no Python with pandas, scipy and scikit-learn (bash $SK/scripts/setup.sh deps installs them)"; return 3; }; export CERT_PYTHON=$(winpath "$p");;
    r) has Rscript || { echo "SKIPPED r: Rscript not found"; return 3; };;
    stata) stata_bin || { echo "SKIPPED stata: Stata not found"; return 3; };;
  esac
  cp "$SK/selftest/$ex/$src" "$SK/selftest/$ex/SPEC.md" "$SK"/selftest/data/*.csv "$run/in/"
  echo "=== self-test: $ex ==="
  bash "$SK/scripts/certify.sh" ${MODE[@]+"${MODE[@]}"} -s "$run/in/SPEC.md" -d "$run/in" -o "$run/run" "$run/in/$src"; local rc=$?
  echo; "$PYBIN" "$SK/scripts/cert.py" selftest "$run/run" "$SK/selftest/$ex/KEY.json"; echo "run folder: $run/run (driver exit code $rc)"; return $rc
}
if [ "$WHAT" = check ]; then
  mkdir -p "$OUT"; printf 'AGENT_MODE=pair\nSEAT_S=claude\nSEAT_X=claude:sonnet\nSEAT_C=claude\nSEAT_F=claude\n' > "$OUT/seats.env"
  export CLAUDE_BIN="$SK/selftest/mock/claude" CERBERUS_AGENTS="$OUT/seats.env" CERBERUS_LEAN=0
  echo "Check of the installation: no AI is used and nothing is counted against a subscription."
  one python > "$OUT/check.log" 2>&1; rc=$?
  if [ $rc = 0 ] && grep -q '^# Certificate — CERTIFIED' "$OUT/python/run/CERTIFICATE.md" 2>/dev/null; then
    echo "CHECK PASSED: every step of the pipeline ran on this computer ($(uname -s))."
  else
    echo "CHECK FAILED (exit code $rc). The last lines of the record follow; the full record is $OUT/check.log"; tail -n 25 "$OUT/check.log"
  fi; exit $rc
elif [ "$WHAT" = all ]; then
  for ex in python r stata clean; do one $ex; done
  echo; echo "=== summary ==="; "$PYBIN" - "$OUT" <<'PY'
import json, glob, os, sys
for f in sorted(glob.glob(os.path.join(sys.argv[1], '*', 'run', 'selftest_score.json'))):
    s = json.load(open(f, 'rb')); c = 'certified' if s['certified'] else 'not certified'
    if s['planted']: print(f"{s['example']:7} {s['mode']:4} recall {s['found']}/{s['planted']}  still in code {s['still_present']}  unmatched findings {s['unmatched']}  {c}")
    else: print(f"{s['example']:7} {s['mode']:4} false alarms {s['findings']}  lines changed {s['changed_lines']}  {c}")
PY
else one "$WHAT"; fi
