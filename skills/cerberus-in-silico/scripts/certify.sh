#!/bin/bash
# Cerberus in Silico: certify analysis code. Code in (Python / R / Stata / SPSS ...) -> corrected code out, checked independently.
#
# usage: bash certify.sh [-m full|lite] [-s SPEC.md] [-d DATA_DIR] [-o OUT_DIR] [-r MAX_ROUNDS] <code file or folder> [more files ...]
#   -m  mode: full (default) or lite (fewer sessions, see docs/LITE.md). Without -m: $CERBERUS_MODE, else the mode
#       chosen in setup (setup.sh mode ...), else full. A run folder keeps the mode it was started with.
#   -s  what the code is for, if the author wrote it down (optional; otherwise the goal is read from the code)
#   -d  folder with the input data, if not next to the code (optional; without data the checks are by reading and synthetic runs)
#   -o  run folder (default: next to the code, <name>_certified)
#   -r  maximum rounds of fix + certification (default 3 in full mode, 2 in lite)
#
# Stages (the driver is this script, not an agent; every stage leaves a file and a finished stage is skipped on restart):
#   0 intake      no tokens   copy, language, how to run, data present?, static checks            -> INTAKE.md
#   0b baseline   no tokens   the original is run twice in a private copy; the input data are profiled   -> BASELINE.md, DATA_PROFILE.md
#   1 methods     no session: a script recognises the methods in the code and collects their principle cards -> METHOD_BRIEF.md
#   2 audit       seat X ∥ seat C, separate, no discussion, evidence required; C holds the cards and is the method reviewer
#                 then a script applies the materiality threshold                                   -> findings_X.md, findings_C.md
#   2m method fit (both modes, advisory) one session judges, alongside the audit, whether the method suits the data and the
#                 research question; no bearing on certification                                -> DATA_SHAPE.md, METHOD_FIT.md
#   2b (full)     only if C names a method that has no card: seat S reads the books for it, writes the card, checks the code -> findings_S.md
#   2c checks     no tokens   the reviewers' check scripts are run on the original; findings are grouped -> FINDINGS_MERGED.md
#     (no finding and every reviewer PASS -> certified unchanged, stages 3-4 skipped)
#   3 fix         one session: smallest change per real defect; same inputs, goal, outputs (a script precheck can send items back once) -> work/, LEDGER.md
#   3b compare    no tokens   corrected code is run; every output line whose numbers changed is listed; the checks are rerun -> OUTPUT_DIFF_r<k>.md, CHECKS_r<k>.md, blind_r<k>/
#   4 certify     full: new X ∥ new C sessions, both must PASS; lite: ONE new session whose model differs from the fixer's
#                                                                                                  -> cert_r<k>_<X|C>.md
#     (otherwise back to 3 with the certifiers' findings, up to MAX_ROUNDS)
#   5 finish      no tokens   certified/, CHANGES.diff, CERTIFICATE.md, REPORT.docx, METHOD_FIT.docx
#
# Agents: when Codex and Claude are both usable, Codex leads (reviewer C, who is also the method reviewer; seat S; the fixer) and Claude is reviewer X; on a machine with Claude Code only, two different
#   Claude models (see agents.sh). Other arrangements: `agents.sh detect`, ASK THE USER, `agents.sh set ...` (saved once per machine).
# env: CODEX_BIN, CLAUDE_BIN, GEMINI_BIN; CERBERUS_AGENTS (seat file, default ~/.claude/cerberus_agents.env);
#      CERBERUS_BOOKS (default ~/.claude/reference_books); CERT_SKIP_METHOD=1 gives the auditors no principle cards and skips stages 2b and 2m; CERT_SKIP_FIT=1 skips stage 2m alone;
#      CERT_NO_RUN=1 (driver runs nothing), CERT_ENTRY (entry file when there are several), CERT_RUN_TIMEOUT (s, default 900),
#      CERT_COPY_LIMIT_GB (default 2: the driver runs code only against a private copy of the data);
#      CERBERUS_PY (Python for the pipeline's own scripts; default the setup environment, else python3), CERT_PYTHON (Python that runs the code under review).
# exit: 0 certified · 1 a stage failed · 2 usage · 3 not certified · 4 seats · 5 Codex sandbox · 6 folder in use · 7 source changed · 8 an agent is not logged in · 9 no connection
#      CERT_MAX_CARDS (cards given to the auditors, default 10), CERT_CHECK_TIMEOUT (s, per check script), CERT_PROFILE_MB (largest data file profiled).
# Runs with bash 3.2 or later (macOS and Linux); needs no flock.
set -u -o pipefail
SK=$(cd "$(dirname "$0")/.." && pwd)
. "$SK/scripts/agents.sh"                                  # seats, PYBIN, saved_mode, abspath
usage() { sed -n 2,11p "$0"; exit 2; }
SPEC=""; DATA=""; OUT=""; MAXR=""; MODE=""
while getopts "m:s:d:o:r:" o; do case $o in m) MODE=$OPTARG;; s) SPEC=$(abspath "$OPTARG");; d) DATA=$(abspath "$OPTARG");; o) OUT=$OPTARG;; r) MAXR=$OPTARG;; *) usage;; esac; done
shift $((OPTIND-1)); [ $# -ge 1 ] || usage
PY() { "$PYBIN" -X utf8 "$SK/scripts/cert.py" "$@"; }
MF() { "$PYBIN" -X utf8 "$SK/scripts/methodfit.py" "$@"; }   # method fit (advisory): data shape, packet, check, one-page document
SK=$(winpath "$SK"); export CERBERUS_BOOKS=$(winpath "${CERBERUS_BOOKS:-$HOME/.claude/reference_books}")
export PYTHONDONTWRITEBYTECODE=1   # no __pycache__ in the run folder: compiled files are not part of the code under review
SRC=(); for f in "$@"; do [ -e "$f" ] || { echo "not found: $f"; exit 1; }; SRC+=("$(abspath "$f")"); done
if [ -z "$OUT" ]; then b=$(basename "${SRC[0]}"); OUT="$(dirname "${SRC[0]}")/${b%.*}_certified"; fi
mkdir -p "$OUT/review/logs"; OUT=$(abspath "$OUT"); cd "$OUT" || exit 1; RV=review; LG=$RV/logs

# one driver per run folder (a directory as the lock: works where flock does not exist; a lock left by a dead process is taken over)
LOCK="$OUT/.lock.d"
if ! mkdir "$LOCK" 2>/dev/null; then
  op=$(cat "$LOCK/pid" 2>/dev/null || true)
  if [ -n "$op" ] && kill -0 "$op" 2>/dev/null; then echo "another run (process $op) is using $OUT"; exit 6; fi
  rm -rf "$LOCK"; mkdir "$LOCK" || { echo "cannot lock $OUT"; exit 6; }
fi
echo $$ > "$LOCK/pid"; trap 'rm -rf "$LOCK"' EXIT

# mode: a resumed run keeps its own; otherwise -m, $CERBERUS_MODE, the setup choice, full
if [ -s $RV/MODE.txt ]; then M0=$(cat $RV/MODE.txt); [ -n "$MODE" ] && [ "$MODE" != "$M0" ] && echo "note: this run folder was started in $M0 mode and stays in it (use a new -o folder for $MODE mode)"; MODE=$M0
else MODE=${MODE:-${CERBERUS_MODE:-$(saved_mode)}}; MODE=${MODE:-full}; fi
case "$MODE" in full|lite) ;; *) echo "-m must be full or lite"; exit 2;; esac
echo "$MODE" > $RV/MODE.txt; export CERBERUS_MODE=$MODE
[ "$MODE" = lite ] && LITE=1 || LITE=0
MAXR=${MAXR:-$([ $LITE = 1 ] && echo 2 || echo 3)}
[[ "$MAXR" =~ ^[1-9]$ ]] || { echo "-r must be a number from 1 to 9"; exit 2; }

say() { echo "$(date '+%H:%M:%S') $*" | tee -a $LG/driver.log; }
finish() { say "Step 4 of 4 · Finish: writing the corrected code, the report and the certificate"; PY finish "$OUT" "$1" | tee -a $LG/driver.log; wait; [ "${FIT:-0}" = 1 ] && MF docx "$OUT" 2>&1 | tee -a $LG/driver.log; head -1 CERTIFICATE.md | grep -q '^# Certificate — CERTIFIED' && exit 0; exit "${2:-3}"; }
"$PYBIN" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)' 2>/dev/null || { echo "Python 3.9+ is needed ($PYBIN): run  bash $SK/scripts/setup.sh deps"; exit 1; }

# seats: which agent (vendor and model) does which job; see agents.sh
load_seats || exit 4
if [ -s $RV/SEATS.txt ]; then . $RV/SEATS.txt; else printf 'SEAT_S=%s\nSEAT_X=%s\nSEAT_C=%s\nSEAT_F=%s\n' "$SEAT_S" "$SEAT_X" "$SEAT_C" "$SEAT_F" > $RV/SEATS.txt; fi   # a resumed run keeps its seats
LS=$(seat_label $SEAT_S); LX=$(seat_label $SEAT_X); LC=$(seat_label $SEAT_C); LF=$(seat_label $SEAT_F)
run_S() { seat_run "$1" "$SEAT_S" "$2" "$OUT" "$OUT/$LG" "$CERBERUS_BOOKS"; }
run_X() { seat_run "$1" "$SEAT_X" "$2" "$OUT" "$OUT/$LG"; }
run_C() { seat_run "$1" "$SEAT_C" "$2" "$OUT" "$OUT/$LG"; }
run_F() { seat_run "$1" "$SEAT_F" "$2" "$OUT" "$OUT/$LG"; }
run_for() { case $1 in X) echo run_X;; *) echo run_C;; esac; }
# certifiers: full = X and C, both must pass; lite = one, from the seat whose model differs from the fixer's
if [ $LITE = 1 ]; then if [ "$(_vm "$SEAT_X")" != "$(_vm "$SEAT_F")" ]; then KS="X"; else KS="C"; fi; else KS="X C"; fi

# A reviewer file counts only through these tests (cert.py gate / verdict), never through its mere existence:
verdict()  { PY verdict "$1"; }                                   # PASS | FAIL | INVALID | MISSING  (last 'Verdict:' line, exact)
complete() { PY gate "$1" "$2" > /dev/null 2>&1; }                # all required sections present and consistent with the verdict
decided()  { local v; v=$(verdict "$1"); [ "$v" = FAIL ] || { [ "$v" = PASS ] && complete "$1" "$2"; }; }   # a FAIL stands as it is; a PASS must be complete
passed()   { [ "$(verdict "$1")" = PASS ] && complete "$1" "$2"; }
sandbox_stop() { # a Codex session that could not start its sandbox: stop with the question for the user instead of a useless retry
  local f; for f in $LG/*.log; do [ -e "$f" ] && codex_blocked "$f" || continue
    say "STOPPED: the Codex sandbox cannot start on this node ($(grep -m1 'bwrap:' "$f" | cut -c1-140))."
    say "ASK THE USER: (1) run on a node with an ordinary /tmp (e.g. a login node), or (2) allow Codex to run without its sandbox: bash $SK/scripts/agents.sh sandbox danger-full-access . Then run the same command again; finished stages are kept."
    mv "$f" "$f.sandbox_failed"; exit 5; done; }
# A session that could not log in to its agent, or could not reach its server, ends with no usable output. The test reads only
# where the agent itself reports the error (the result field of Claude's JSON; the last lines of a Codex or Gemini log),
# never the text a session read or wrote.
NET_RE="Can't reach the API server|getaddrinfo ENOTFOUND|ECONNREFUSED|ECONNRESET|ETIMEDOUT|Could not resolve host|error sending request"
auth_msg() { # file : prints the agent's own login or connection error, if that is how the session ended
  case $1 in *.json) grep -m1 -ioE "\"result\":\"[^\"]*(Failed to authenticate|Not logged in|Invalid API key|OAuth session expired|$NET_RE)[^\"]*" "$1" | cut -c11-170;;
             *) tail -n 5 "$1" 2>/dev/null | grep -m1 -ioE "(401 Unauthorized|Not logged in|Failed to authenticate|Invalid API key|$NET_RE)[^\"]*" | cut -c1-160;; esac; }
login_failed() { local f; for f in "$LG/$1".json "$LG/$1".err "$LG/$1".log; do [ -s "$f" ] && [ -n "$(auth_msg "$f")" ] && return 0; done; return 1; }
login_stop() { # stop with the one action for the user instead of a useless retry or a misleading "not certified"
  local f m n="" net=""; for f in $LG/*.json $LG/*.err $LG/*.log; do [ -s "$f" ] && [ "$(basename "$f")" != driver.log ] || continue; m=$(auth_msg "$f"); [ -n "$m" ] || continue
    if echo "$m" | grep -qiE "$NET_RE"; then net=1; [ -n "$n" ] || say "STOPPED: session $(basename "${f%.*}") could not reach its server ($m)."
    else [ -n "$n" ] || say "STOPPED: session $(basename "${f%.*}") could not log in to its agent ($m)."; fi
    n=1; mv "$f" "$f.not_started"; done
  [ -n "$n" ] || return 0
  if [ -n "$net" ]; then say "TELL THE USER: the internet connection or the agent's service was not reachable. Nothing is wrong with the code. Check the connection and run the same command again; finished stages are kept."; exit 9; fi
  say "TELL THE USER: open $TERMINAL, start the agent's command-line program (claude, codex or gemini), log in, and then run the same command again. Finished stages are kept."
  exit 8; }
for f in $LG/*.json $LG/*.err $LG/*.log; do [ -s "$f" ] && [ "$(basename "$f")" != driver.log ] && [ -n "$(auth_msg "$f")" ] && mv "$f" "$f.not_started"; done   # logs of an earlier attempt that could not start
HEAD="Run folder (your working directory): $OUT . Skill folder: $SK . Reference library CERBERUS_BOOKS = $CERBERUS_BOOKS . Python for the pipeline's scripts (booklib.py): $PYBIN .$([ $WIN = 1 ] && echo " This computer runs Windows and your shell is Git Bash: whenever you pass a path to a program, write it in the form C:/Users/... (as the paths above), never in the form /c/Users/... .")"
pk() { PY packet "$OUT" "$@" >> $LG/driver.log 2>&1 || { say "could not build the packet for $*"; exit 1; }; }   # one file per role: instructions + material
review() { # name, output file, kind, run function, prompt : run; if the output is missing or incomplete, one more session told exactly what is missing
  local i miss=""
  for i in 0 1; do decided "$2" "$3" && { [ $i = 0 ] || [ "$3" != certifier ] || complete "$2" "$3"; } && return 0   # a certifier's FAIL gets one chance to state what makes it material
    if [ $i = 1 ]; then login_failed "$1" && return 1; codex_blocked "$LG/$1.log" && return 1; miss=$(PY gate "$2" "$3" 2>&1 | tail -1); say "  $1: output not accepted ($(echo "$miss" | cut -c1-160)); one more session"; fi
    $4 "$1$([ $i = 1 ] && echo _retry)" "$5$([ $i = 1 ] && echo " Your previous session left the output incomplete: $miss . Continue from the files already written, supply what is missing, and finish.")"
  done; decided "$2" "$3"; }
say "mode: $MODE · fixer: $LF · reviewers: X = $LX, C = $LC · at most $MAXR round(s)"

# ---- 0 intake (a run folder belongs to one version of the submitted code)
if [ ! -s INTAKE.md ]; then PY intake "$OUT" ${SPEC:+--spec "$SPEC"} ${DATA:+--data "$DATA"} "${SRC[@]}" >> $LG/driver.log; [ -s INTAKE.md ] && [ -d work ] || { echo "intake failed (see $OUT/$LG/driver.log)"; exit 1; }; PY overview "$OUT" | tee -a $LG/driver.log
else for f in "${SRC[@]}"; do [ -f "$f" ] && ! cmp -s "$f" "original/$(basename "$f")" && { say "STOPPED: $f has changed since this run folder was created. Use a new folder (-o) for the new version."; exit 7; }; done; fi

# ---- 0b baseline: run the original twice (no tokens). Does it run? Does it give the same numbers twice?
if [ ! -s $RV/BASELINE.md ]; then say "Step 1 of 4 · Prepare: your code is run twice and the data are profiled (no AI; about a minute)"
  PY run "$OUT" original base1 >> $LG/driver.log 2>&1; PY run "$OUT" original base2 >> $LG/driver.log 2>&1
  PY outdiff "$OUT" base1 base2 BASELINE.md "Baseline: the original code run twice (lines that differ are not reproducible: unseeded randomness, order dependence, or state)" >> $LG/driver.log 2>&1
  say "  $(cat $RV/runs/base1.status 2>/dev/null)"
fi
[ -s $RV/DATA_PROFILE.md ] || say "  data profile: $(PY profile "$OUT" 2>&1 | tail -1)"

# ---- 1 methods: a script recognises the methods the code uses and collects their principle cards (no tokens, both modes)
if [ ! -s $RV/METHOD_BRIEF.md ]; then say "  matching the methods in the code to the reference cards"; PY cardmatch "$OUT" | tee -a $LG/driver.log; fi

# ---- 2m method fit (advisory, both modes): one session (seat C's model) judges whether the method suits the data structure,
#      the assumptions on the principle cards and the research question (the choice of method, not its implementation); it runs
#      alongside the two auditors and ends with them (the audit's wait covers it). It changes no code, does not affect
#      certification, and its failure does not stop the run. With neither data nor a paper there is no basis: no session runs and
#      METHOD_FIT.docx says that the method fit was not assessed. -> review/DATA_SHAPE.md, review/METHOD_FIT.md, METHOD_FIT.docx.
[ "${CERT_SKIP_FIT:-0}" = 1 ] || [ "${CERT_SKIP_METHOD:-0}" = 1 ] && FIT=0 || FIT=1
[ $FIT = 1 ] && { [ -s $RV/DATA_SHAPE.md ] || MF shape "$OUT" >> $LG/driver.log 2>&1; }
if [ $FIT = 1 ] && ! MF check "$OUT" > /dev/null 2>&1; then
  if ! MF basis "$OUT" > /dev/null; then say "  method fit: not assessed (neither input data nor a paper was submitted)"
  else
    MF packet "$OUT" >> $LG/driver.log 2>&1
    say "  method fit: one further reviewer ($LC) judges whether the method suits the data and the research question (alongside the audit)"
    FITP="$HEAD Read $RV/packet_methodfit.md in full (it holds your instructions and all the material) and do what it says. You are reviewer M. Write $RV/METHOD_FIT.md; scratch in $RV/fit/."
    ( run_C M "$FITP"; MF check "$OUT" > $RV/fit/check.txt 2>&1 || run_C M_retry "$FITP Your previous session left the output incomplete ($(cat $RV/fit/check.txt)). Continue from the file already written, supply what is missing, and finish." ) &
  fi
fi

# ---- 2 independent audit: two seats in parallel, each in a private folder with a random name that the other is not told,
#      so that neither can come across the other's work in progress. Outputs are collected when both have finished.
if ! decided $RV/findings_X.md auditor || ! decided $RV/findings_C.md auditor; then say "Step 2 of 4 · Audit: two reviewers ($LX, $LC) read the code independently (usually 5 to 10 minutes)"
  AU="(it holds your instructions and all the material) and do what it says."
  for w in X C; do
    [ -s $RV/.iso_$w ] || printf 'a_%05d%05d%05d\n' $RANDOM $RANDOM $RANDOM > $RV/.iso_$w
    d=$RV/$(cat $RV/.iso_$w); mkdir -p $d/checks $d/scratch; pk auditor $w; mv $RV/packet_auditor_$w.md $d/packet.md
    [ -s $RV/findings_$w.md ] && [ ! -s $d/findings.md ] && cp $RV/findings_$w.md $d/findings.md
  done
  DX=$RV/$(cat $RV/.iso_X); DC=$RV/$(cat $RV/.iso_C)
  PRIV="Other reviewers are working in parallel. Your own folder is the only place under $RV you may list, read or write: do not look at anything else under $RV (the material you need is in your packet)."
  review X $DX/findings.md auditor run_X "$HEAD Read $DX/packet.md in full $AU You are auditor X (you read forward, as the data flow). Your folder: $DX . $PRIV Write your findings to $DX/findings.md, check scripts to $DX/checks/, anything else to $DX/scratch/." &
  review C $DC/findings.md auditor run_C "$HEAD Read $DC/packet.md in full $AU You are auditor C (you read backward, from each reported number, and you are the method reviewer: you check the methods against the principle cards). Your folder: $DC . $PRIV Write your findings to $DC/findings.md, check scripts to $DC/checks/, anything else to $DC/scratch/." &
  wait; login_stop; sandbox_stop
  mkdir -p $RV/checks
  for w in X C; do d=$RV/$(cat $RV/.iso_$w)
    [ -s $d/findings.md ] && cp $d/findings.md $RV/findings_$w.md && PY triage $RV/findings_$w.md auditor >> $LG/driver.log 2>&1
    for f in $d/checks/$w[0-9]*.*; do [ -f "$f" ] && cp -f "$f" $RV/checks/; done
  done
  decided $RV/findings_X.md auditor && decided $RV/findings_C.md auditor || { say "stage 2 failed: an auditor's output was not accepted (X: $(PY gate $RV/findings_X.md auditor | cut -c1-120); C: $(PY gate $RV/findings_C.md auditor | cut -c1-120))"; finish "NOT CERTIFIED (stage 2 failed)" 1; }
  for w in X C; do d=$RV/$(cat $RV/.iso_$w); [ -d $d ] && { rm -rf $RV/scratch_$w; mv $d $RV/scratch_$w; }; done; rm -f $RV/.iso_X $RV/.iso_C
fi

# ---- 2b (full mode) methods the code uses that have no principle card: one S session reads the books for these only, writes the card,
#      checks the code against it. Skipped when C named none, in lite mode, with CERT_SKIP_METHOD=1, or without book sections.
#      Its failure does not stop the run: the methods are then listed as not verified on the certificate.
SF=""
if [ $LITE = 0 ] && [ "${CERT_SKIP_METHOD:-0}" != 1 ] && [ ! -e $RV/methods_done ]; then
  NC=$(PY nocard "$OUT" | tr '\n' ';' | sed 's/;$//; s/;/; /g')
  if [ -n "$NC" ] && [ -d "$CERBERUS_BOOKS/md" ]; then say "  a method without a reference card ($NC): one more session reads the textbooks ($LS; usually 5 to 10 minutes)"
    pk methods
    review S $RV/findings_S.md methods run_S "$HEAD Read $RV/packet_methods.md in full (it holds your instructions and all the material) and do what it says." || true
    if decided $RV/findings_S.md methods; then   # every quoted principle must be on the page it cites; one more session to repair
      for i in 0 1; do "$PYBIN" -X utf8 "$SK/scripts/booklib.py" verify $RV/findings_S.md > $RV/citations_S.txt 2>&1 && break
        [ $i = 0 ] && grep -q '^FAIL' $RV/citations_S.txt && run_S S_cite "$HEAD You are reviewer S of this run. The citation check failed (see $RV/citations_S.txt): for each failed citation copy the quote exactly from the section file and cite the page of the <!-- p.N --> marker above it (correct the card too), or mark the finding 'void' in $RV/findings_S.md. Keep the last line of findings_S.md as the verdict. Do nothing else."
      done; say "  $(tail -1 $RV/citations_S.txt)"
    else say "  stage 2b did not deliver a valid report: these methods are listed as not verified"; [ -e $RV/findings_S.md ] && mv $RV/findings_S.md $RV/findings_S.invalid.md; fi
    sandbox_stop
  elif [ -n "$NC" ]; then say "methods without a principle card ($NC): no book sections installed, so they are listed as not verified"; fi
  : > $RV/methods_done
fi
[ -s $RV/findings_S.md ] && SF="$RV/findings_S.md"

N=$(PY open "$OUT" $SF $RV/findings_X.md $RV/findings_C.md)
say "  audit finished: $N findings with evidence (${SF:+S $(verdict $RV/findings_S.md), }X $(verdict $RV/findings_X.md), C $(verdict $RV/findings_C.md))"
if [ "$N" = 0 ] && passed $RV/findings_X.md auditor && passed $RV/findings_C.md auditor && { [ -z "$SF" ] || passed $SF methods; }; then finish "CERTIFIED"; fi
FF1="Findings to answer: ${SF:+$SF, }$RV/findings_X.md, $RV/findings_C.md."
# reviewers' check scripts: each must show its defect on the original code to count later (no tokens); findings on the same lines grouped
if [ ! -s $RV/FINDINGS_MERGED.md ]; then chmod a-w $RV/checks/* 2>/dev/null
  say "  check scripts: $(PY runchecks "$OUT" base2 0 2>&1 | tail -1)"; say "  $(PY merged "$OUT" 2>&1 | tail -1)"; fi

# ---- 3-4 fix, then certify with new sessions, until every certifier passes
for k in $(seq 1 $MAXR); do
  fixed() { grep -q "^Round $k done" $RV/LEDGER.md 2>/dev/null && "$PYBIN" -c "import json,sys; json.load(open('$RV/CHANGES.json', 'rb'))" 2>/dev/null; }
  certs() { local w; for w in $KS; do decided $RV/cert_r${k}_$w.md certifier || return 1; done; }
  allpass() { local w; for w in $KS; do passed $RV/cert_r${k}_$w.md certifier || return 1; done; }
  if ! fixed; then say "Step 3 of 4 · Fix and verify$([ $k = 1 ] || echo ", round $k"): one session ($LF) corrects each demonstrated error (usually 3 to 6 minutes)"; chmod -R u+w work; RB0=$(grep -ci rebutted $RV/LEDGER.md 2>/dev/null); RB0=${RB0:-0}
    if [ $k = 1 ]; then FF=$FF1; else FF="Findings to answer: the certifier report(s) of round $((k-1)): $(for w in $KS; do printf '%s ' "$RV/cert_r$((k-1))_$w.md"; done)(every 'not closed' row and every new finding). Append to $RV/LEDGER.md."; fi
    for i in 0 1; do fixed && break; pk fixer $k; run_F F$k$([ $i = 1 ] && echo _retry) "$HEAD Read $RV/packet_fixer_r$k.md in full (it holds your instructions and all the material) and do what it says. This is round $k. $FF$([ $i = 1 ] && echo " Your previous session did not finish: the round needs the line 'Round $k done' in $RV/LEDGER.md and a valid JSON list in $RV/CHANGES.json.")"; done
    fixed || { sandbox_stop; say "stage 3 failed in round $k (see $LG)"; finish "NOT CERTIFIED (fixer did not finish round $k)" 1; }
    # bookkeeping a script can see (a finding with no ledger row, a change with no FIX mark, code that no longer compiles):
    # one short session for the fixer now is cheaper than certifiers discovering it and a whole further round
    PC=$(PY precheck "$OUT" $k 2>&1) || { say "  pre-certification check: $(echo "$PC" | wc -l | tr -d ' ') item(s) sent back to the fixer"; echo "$PC" > $RV/precheck_r$k.txt
      run_F F${k}_pre "$HEAD You are the fixer of round $k of this run; your instructions are in $RV/packet_fixer_r$k.md (read the FIXER part again if needed). A script found these gaps in your round: $(echo "$PC" | tr '\n' ' ') . Close each one (add the missing ledger rows with a decision and evidence, mark every changed block with its FIX comment, repair what does not compile, complete $RV/CHANGES.json). Change nothing else. Keep the line 'Round $k done' as the last line of the round's section."
      fixed || { say "stage 3 failed in round $k after the pre-certification check"; finish "NOT CERTIFIED (fixer did not finish round $k)" 1; }; }
    # no progress: the same code as the last round failed on, and no new rebuttal to judge. Another certification would repeat the last one.
    if [ $k -gt 1 ] && [ "$(PY treesha work)" = "$(cat $RV/work_r$((k-1)).sha 2>/dev/null)" ] && [ "$(grep -ci rebutted $RV/LEDGER.md)" = "$RB0" ]; then
      say "round $k: the fixer changed nothing and rebutted nothing new; stopping (the open items need the author)"; finish "NOT CERTIFIED (no progress in round $k: the open items in review/cert_r$((k-1))_*.md need the author's decision)" 3; fi
    rm -f $RV/cert_r${k}_[XC].md $RV/OUTPUT_DIFF_r$k.md $RV/CHECKS_r$k.md        # nothing judged before this fix may count for this round
  fi
  if ! certs; then   # stage 3b, redone whenever the round is not yet certified: snapshot, hash, stripped copy, run, compare (no tokens)
    chmod -R a-w work                                           # the code the certifiers judge is the code that is released
    n=$(PY diff "$OUT" $k) && PY blind "$OUT" $k > /dev/null || { say "could not snapshot round $k"; finish "NOT CERTIFIED (stage 3b failed)" 1; }
    PY run "$OUT" work fix_r$k >> $LG/driver.log 2>&1
    say "  round $k: $n changed code lines vs original; changed output lines: $(PY outdiff "$OUT" base1 fix_r$k OUTPUT_DIFF_r$k.md "Outputs: original code vs corrected code, round $k")"
    say "  reviewers' checks on the corrected code: $(PY runchecks "$OUT" fix_r$k $k 2>&1 | tail -1)"
    say "  new reviewers check the corrected code (usually 5 to 10 minutes; $(for w in $KS; do [ $w = X ] && printf '%s ' "$LX" || printf '%s ' "$LC"; done))"
    DF="This is certification round $k. Annotated diff for step c: $RV/diff_r$k.diff$([ $k -gt 1 ] && echo " ; changes since the previous round: $RV/diff_r${k}_since_prev.diff")."
    pk certifier $k; CE="Read $RV/packet_certifier_r$k.md in full (it holds your instructions and the material for step a) and do what it says."
    for w in $KS; do
      review K${k}$w $RV/cert_r${k}_$w.md certifier $(run_for $w) "$HEAD $CE You are certifier $w. $DF Write $RV/cert_r${k}_$w.md, scratch in $RV/scratch_$w$k/." &
    done
    wait; login_stop; sandbox_stop
    for w in $KS; do t=$(PY triage $RV/cert_r${k}_$w.md certifier "$OUT" 2>&1 | tail -1); [ "${t%% *}" != 0 ] && say "  certifier $w: $t (below the materiality threshold)"; done
    certs || { say "stage 4 failed in round $k: a certifier's output was not accepted (see $LG)"; finish "NOT CERTIFIED (a certifier did not deliver a valid report in round $k)" 1; }
  fi
  say "  verdicts of round $k: $(for w in $KS; do printf '%s %s  ' $w "$(verdict $RV/cert_r${k}_$w.md)"; done)"
  if allpass; then finish "CERTIFIED"; fi
done
finish "NOT CERTIFIED (not every certifier passed within $MAXR rounds)" 3
