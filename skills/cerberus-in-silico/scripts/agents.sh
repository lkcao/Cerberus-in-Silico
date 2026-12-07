#!/bin/bash
# Which AI coding agents sit in which seat. Used by certify.sh and build_cards.sh.
#
#   bash agents.sh detect                         what is installed and logged in, the saved choice, and what to ask the user
#   bash agents.sh set pair <A> <B>               two families; A leads (method reviewer, fixer), B is the second reviewer, e.g.  set pair codex claude
#   bash agents.sh set single <A> <MODEL_1> <MODEL_2>     one family, two DIFFERENT models, e.g.  set single claude opus sonnet
#   bash agents.sh set custom S=<seat> X=<seat> C=<seat> F=<seat>
#   bash agents.sh sandbox workspace-write|danger-full-access     how Codex sessions are confined (see below)
#   source agents.sh                              gives seat_run, seat_label, load_seats and SEAT_S / SEAT_X / SEAT_C / SEAT_F
#
# Seats: S = method reviewer for methods without a principle card (full mode, stage 2b), X = auditor reading forward, C = auditor reading backward and method reviewer, F = fixer.
# A seat is  vendor[:model[:effort]]  with vendor = claude | codex | gemini; an empty model means that CLI's default model.
#
# The rule: the two reviewer seats X and C are filled by two different families when the user has two, and by two different
# MODELS of one family when the user has only one. Reviewers that err the same way certify each other's errors, so the same
# model twice (even at different reasoning effort) is refused. Without a saved choice the defaults apply: Codex leads and
# Claude is reviewer X when both are usable; with Claude Code only, opus and sonnet. For any other arrangement the calling
# agent runs `detect`, asks the user, and saves the answer with `set` in $CERBERUS_AGENTS (default ~/.claude/cerberus_agents.env).
#
# Codex sandbox: Codex runs its commands inside a sandbox that lets it write only in the run folder (workspace-write).
# On cluster nodes where /tmp is a private per-job mount (Slurm), that sandbox cannot start ("bwrap: Can't mkdir parents ...")
# and every Codex command fails. The choices are then: run on a node with an ordinary /tmp (a login node), or let Codex run
# without its sandbox (danger-full-access: it is then confined only by its instructions, as the other headless sessions are).
# That is the user's decision: ASK, then `agents.sh sandbox danger-full-access`. Saved next to the seats.
AGF=${CERBERUS_AGENTS:-$HOME/.claude/cerberus_agents.env}; SBF=$AGF.sandbox
# Settings made in setup (setup.sh): the mode (full | lite) and the Python that runs the pipeline's own scripts.
SETF=${CERBERUS_SETTINGS:-$HOME/.claude/cerberus_setup.env}; VENV=${CERBERUS_VENV:-$HOME/.claude/cerberus_venv}
. "$(dirname "${BASH_SOURCE[0]}")/platform.sh"            # WIN, winpath, base_python, venv_python, no_pathconv
if [ -n "${CERBERUS_PY:-}" ]; then PYBIN=$CERBERUS_PY; elif venv_python "$VENV" > /dev/null; then PYBIN=$(venv_python "$VENV"); else PYBIN=$(base_python || echo python3); fi
PYBIN=$(winpath "$PYBIN")
saved_mode() { local m; m=$(sed -n 's/^CERBERUS_MODE=//p' "$SETF" 2>/dev/null | tail -1); case "$m" in lite|full) echo "$m";; *) echo "";; esac; }
abspath() { if command -v realpath > /dev/null 2>&1; then winpath "$(realpath "$1")"; else "$PYBIN" -c 'import os,sys; print(os.path.realpath(sys.argv[1]).replace(os.sep, "/"))' "$1"; fi; }
CX=${CODEX_BIN:-codex}; CL=${CLAUDE_BIN:-claude}; GM=${GEMINI_BIN:-gemini}
# the Codex desktop app (macOS) carries the command-line program without putting it on the PATH
if [ -z "${CODEX_BIN:-}" ] && ! command -v codex > /dev/null 2>&1; then
  for _c in /Applications/Codex.app/Contents/Resources/codex-cli/bin/codex "$HOME/Applications/Codex.app/Contents/Resources/codex-cli/bin/codex"; do [ -x "$_c" ] && { CX=$_c; break; }; done; fi

_have() { command -v "$1" > /dev/null 2>&1; }
_bin() { if [ "$1" = codex ]; then echo "$CX"; elif [ "$1" = gemini ]; then echo "$GM"; else echo "$CL"; fi; }   # no case inside $( ): bash 3.2 (macOS) cannot parse it
# Sessions run on the user's subscription login, never on an API key: API keys in the environment are hidden from every
# agent session, and an agent counts as usable only when it is logged in with a subscription account. CERBERUS_ALLOW_API=1
# lifts both rules for a user who has only API access and accepts per-token billing.
API=${CERBERUS_ALLOW_API:-0}
_sub() { if [ "$API" = 1 ]; then no_pathconv "$@"; else no_pathconv env -u ANTHROPIC_API_KEY -u ANTHROPIC_AUTH_TOKEN -u OPENAI_API_KEY -u CODEX_API_KEY -u GEMINI_API_KEY -u GOOGLE_API_KEY "$@"; fi; }
_claude_ok() { _have "$CL" || return 1; local s; s=$(_sub "$CL" auth status 2>/dev/null)
  if [ "$API" = 1 ]; then echo "$s" | grep -q '"loggedIn": *true' || [ -n "${ANTHROPIC_API_KEY:-}" ]; else echo "$s" | grep -q '"loggedIn": *true' && echo "$s" | grep -q '"authMethod": *"claude.ai"'; fi; }
_codex_ok()  { _have "$CX" || return 1; local s; s=$(_sub "$CX" login status 2>&1)
  if [ "$API" = 1 ]; then echo "$s" | grep -qi 'logged in' || [ -n "${OPENAI_API_KEY:-}" ]; else echo "$s" | grep -qi 'logged in using chatgpt'; fi; }
_gemini_ok() { _have "$GM" || return 1
  if [ "$API" = 1 ]; then [ -n "${GEMINI_API_KEY:-}${GOOGLE_API_KEY:-}" ] || ls "$HOME"/.gemini/*cred* "$HOME"/.gemini/*oauth* > /dev/null 2>&1; else ls "$HOME"/.gemini/*cred* "$HOME"/.gemini/*oauth* > /dev/null 2>&1; fi; }
_ok() { case $1 in claude) _claude_ok;; codex) _codex_ok;; gemini) _gemini_ok;; *) return 1;; esac; }
_available() { local v o=""; for v in claude codex gemini; do _ok $v && o="$o $v"; done; echo $o; }
_vm() { local v m e; IFS=: read -r v m e <<< "$1"; echo "$v:$m"; }          # a seat's vendor and model, without effort
_pair() { # A B : A leads (reviewer C, who is also the method reviewer; seat S; the fixer); B is reviewer X
  SEAT_C=$1; SEAT_S=$1; SEAT_F=$1; SEAT_X=$2; }
_single() { # A M1 M2 : M1 takes seat S, the fixer and reviewer C; M2 is reviewer X
  SEAT_S=$1:$2; SEAT_F=$1:$2; SEAT_C=$1:$2; SEAT_X=$1:$3; }
codex_sandbox() { echo "${CODEX_SANDBOX:-$(cat "$SBF" 2>/dev/null || echo workspace-write)}"; }
_tmp_private() { [ -n "${SLURM_JOB_ID:-}" ] && command -v findmnt > /dev/null 2>&1 && findmnt -no SOURCE --target /tmp 2>/dev/null | grep -q "\["; }
# codex_blocked <log>: true if the Codex sandbox could not start in that session
codex_blocked() { grep -qs "bwrap: Can't mkdir parents\|bwrap: .*Permission denied" "$1"; }
_lean_ok() { [ -n "${_LEAN_OK:-}" ] || { if "$CL" --help 2>/dev/null | grep -q -- "--strict-mcp-config" && "$CL" --help 2>/dev/null | grep -q -- "--disable-slash-commands"; then _LEAN_OK=1; else _LEAN_OK=0; fi; export _LEAN_OK; }; echo $_LEAN_OK; }
seat_label() { local v m e n; IFS=: read -r v m e <<< "$1"; case $v in codex) n=Codex;; gemini) n=Gemini;; *) n=Claude;; esac; echo "$n${m:+ $m}${e:+ ($e effort)}"; }

# seat_run <name> <seat> <prompt> <workdir> <logdir> [extra writable dir]
seat_run() { local name=$1 v m e a=(); IFS=: read -r v m e <<< "$2"
  case $v in
  codex)
    [ -n "$m" ] && a+=(-m "$m"); [ -n "$e" ] && a+=(-c "model_reasoning_effort=\"$e\""); [ -n "${6:-}" ] && a+=(--add-dir "$6")
    _sub "$CX" exec --skip-git-repo-check -s "$(codex_sandbox)" ${a[@]+"${a[@]}"} -C "$4" -o "$5/${name}_last.md" "$3" < /dev/null > "$5/$name.log" 2>&1;;
  gemini)   # Gemini CLI, non-interactive, tool calls approved automatically. Not tested by the authors of this pipeline.
    [ -n "$m" ] && a+=(-m "$m"); [ -n "${6:-}" ] && a+=(--include-directories "$6")
    ( cd "$4" && _sub "$GM" ${a[@]+"${a[@]}"} --yolo -p "$3" < /dev/null > "$5/$name.log" 2>&1 );;
  *)
    [ -n "$m" ] && a+=(--model "$m")
    # lean session: none of the user's MCP servers, plugins or skills, and only the six tools a reviewer needs. Same model,
    # same instructions; the base context each turn re-reads falls from about 35k tokens to about 9k. CERBERUS_LEAN=0 turns it off.
    if [ "${CERBERUS_LEAN:-1}" = 1 ] && [ "$(_lean_ok)" = 1 ]; then echo '{"mcpServers":{}}' > "$5/empty_mcp.json"
      a+=(--strict-mcp-config --mcp-config "$5/empty_mcp.json" --disable-slash-commands --tools "Bash,Read,Write,Edit,Grep,Glob"); fi
    ( cd "$4" && _sub "$CL" -p "$3" --permission-mode bypassPermissions --output-format json ${a[@]+"${a[@]}"} < /dev/null > "$5/$name.json" 2> "$5/$name.err" );;   # prompt first: --tools takes every word after it
  esac; }

# load_seats: the saved choice; without one, Codex + Claude if both are usable (the design default); on a machine with
# Claude Code only, two different Claude models (opus takes seat S, the fixer and reviewer C; sonnet is reviewer X), so
# that the pipeline runs out of the box; the certificate says the reviewers are one family. Anything else: stop, so that
# the calling agent asks the user instead of this script guessing.
CLAUDE_ONLY_1=${CERBERUS_CLAUDE_MODEL_1:-opus}; CLAUDE_ONLY_2=${CERBERUS_CLAUDE_MODEL_2:-sonnet}
load_seats() {
  if [ -s "$AGF" ]; then . "$AGF"
  elif _claude_ok && _codex_ok; then _pair codex claude
  elif _claude_ok; then _single claude "$CLAUDE_ONLY_1" "$CLAUDE_ONLY_2"
    echo "note: only Claude Code is usable here; reviewers are two Claude models ($CLAUDE_ONLY_1 and $CLAUDE_ONLY_2). Less independent than two families; the certificate says so. Change with: agents.sh set ..." >&2
  else echo "AGENT SETUP NEEDED: no saved choice, and Claude Code is not usable here (usable: $(_available))." >&2
       echo "Run 'bash $(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/agents.sh detect', ask the user, then 'agents.sh set ...'." >&2; return 4; fi
  if [ "$(_vm "$SEAT_X")" = "$(_vm "$SEAT_C")" ]; then echo "reviewer seats X ($SEAT_X) and C ($SEAT_C) are the same model: they must be two families, or two different models of one family" >&2; return 4; fi
  local s v; for s in "$SEAT_S" "$SEAT_X" "$SEAT_C" "$SEAT_F"; do v=${s%%:*}; _have "$(_bin "$v")" || { echo "seat $s: the $v command is not installed" >&2; return 4; }; done
  export SEAT_S SEAT_X SEAT_C SEAT_F; }

if [ "${BASH_SOURCE[0]}" = "$0" ]; then
  case "${1:-detect}" in
    detect)
      echo "Claude Code : $(_have "$CL" && echo installed || echo 'not installed'), $(_claude_ok && echo 'logged in' || echo 'not logged in')  $("$CL" --version 2>/dev/null | head -1)"
      echo "Codex       : $(_have "$CX" && echo installed || echo 'not installed'), $(_codex_ok && echo 'logged in' || echo 'not logged in')  $("$CX" --version 2>/dev/null | head -1)  $(grep -E '^(model|model_reasoning_effort) *=' ~/.codex/config.toml 2>/dev/null | tr '\n' ' ')"
      echo "Gemini CLI  : $(_have "$GM" && echo installed || echo 'not installed'), $(_gemini_ok && echo 'credentials found' || echo 'no credentials found')  $("$GM" --version 2>/dev/null | head -1)"
      echo "Codex sandbox: $(codex_sandbox)$(_codex_ok && _tmp_private && [ "$(codex_sandbox)" = workspace-write ] && echo '   WARNING: /tmp on this node is a private per-job mount; the Codex sandbox usually cannot start here. ASK THE USER: run on a login node, or allow Codex without its sandbox (agents.sh sandbox danger-full-access).')"
      av=$(_available); n=$(echo $av | wc -w); echo "Usable      : ${av:-none}"
      [ "$API" = 1 ] && echo "Billing     : API keys are allowed (CERBERUS_ALLOW_API=1): sessions may be billed per token." || echo "Billing     : subscription logins only. API keys in the environment are not used (set CERBERUS_ALLOW_API=1 to allow them)."
      if [ -s "$AGF" ]; then echo "Saved choice ($AGF):"; sed 's/^/  /' "$AGF"; else echo "Saved choice: none"; fi
      echo "What to ask the user (once per machine; skip if a saved choice exists and the user does not want to change it):"
      if [ $n -ge 2 ]; then echo "  Two or more families are usable. ASK which two should review. Offer each pair of: $av. Recommended default when both are present: Codex leads (method reviewer and fixer) and Claude is the second reviewer. Then: agents.sh set pair <LEAD> <SECOND>   (default: set pair codex claude)"
        echo "  If the user says they use only one of these, treat it as the single-family case below."
      elif [ "$av" = claude ]; then echo "  Only Claude Code is usable. DEFAULT (used if nothing is saved): two different Claude models, $CLAUDE_ONLY_1 (seat S, fixer, reviewer C) + $CLAUDE_ONLY_2 (reviewer X). Tell the user in one line that two models of one family are less independent than two families (the certificate says so) and that installing Codex or Gemini CLI later improves this; ask only whether they want different models. To save: agents.sh set single claude <MODEL_1> <MODEL_2>"
      elif [ $n = 1 ]; then echo "  Only one family is usable ($av). ASK which two DIFFERENT models of it should fill the two reviewer seats, and say that two models of one family are less independent than two families (the certificate will say so). Suggestions: claude -> opus + sonnet; codex or gemini -> the user names two models they have access to. Then: agents.sh set single $av <MODEL_1> <MODEL_2>   (MODEL_1 also reads and fixes; put the stronger one first)"
      else echo "  No agent is usable."
        if _have "$CL"; then echo "  Claude Code is installed, but its command-line program is not logged in (the login of the desktop app does not carry over to it)."
          echo "  TELL THE USER, in these words: open the Terminal app, type  claude auth login  and press Return, approve in the browser that opens, then say \"set up cerberus\" again."
        else echo "  TELL THE USER: install Claude Code (https://claude.com/claude-code), log in, and say \"set up cerberus\" again."; fi; fi
      for v in codex gemini; do case $v in codex) b=$CX;; *) b=$GM;; esac
        _have $b && ! _ok $v && echo "  Note: $v is installed but not logged in. To use it as a second family the user starts  $v  once in a terminal and signs in."; done;;
    set)
      shift; mode=${1:-}; shift || true
      case "$mode" in
        pair)   [ $# -eq 2 ] && [ "$1" != "$2" ] || { echo "usage: agents.sh set pair <A> <B>   with two different families out of: claude codex gemini"; exit 2; }
                for v in "$1" "$2"; do case $v in claude|codex|gemini) ;; *) echo "unknown family: $v"; exit 2;; esac; _ok $v || echo "warning: $v does not look usable on this machine (not installed or not logged in)"; done; _pair "$1" "$2";;
        single) [ $# -eq 3 ] && [ "$2" != "$3" ] || { echo "usage: agents.sh set single <A> <MODEL_1> <MODEL_2>   two DIFFERENT models of one family (the same model twice is refused)"; exit 2; }
                case $1 in claude|codex|gemini) ;; *) echo "unknown family: $1"; exit 2;; esac; _single "$1" "$2" "$3";;
        custom) for kv in "$@"; do case $kv in S=*) SEAT_S=${kv#S=};; X=*) SEAT_X=${kv#X=};; C=*) SEAT_C=${kv#C=};; F=*) SEAT_F=${kv#F=};; esac; done
                [ -n "${SEAT_S:-}" ] && [ -n "${SEAT_X:-}" ] && [ -n "${SEAT_C:-}" ] && [ -n "${SEAT_F:-}" ] || { echo "custom needs S= X= C= F="; exit 2; }
                [ "$(_vm "$SEAT_X")" != "$(_vm "$SEAT_C")" ] || { echo "X and C must be two families or two different models"; exit 2; };;
        *) sed -n 4,9p "$0"; exit 2;;
      esac
      mkdir -p "$(dirname "$AGF")"; printf '# written by agents.sh set %s on %s\nAGENT_MODE=%s\nSEAT_S=%s\nSEAT_X=%s\nSEAT_C=%s\nSEAT_F=%s\n' "$mode" "$(date +%F)" "$mode" "$SEAT_S" "$SEAT_X" "$SEAT_C" "$SEAT_F" > "$AGF"
      echo "saved to $AGF:"; echo "  method reviewer S (methods without a card): $(seat_label $SEAT_S)"; echo "  reviewer X: $(seat_label $SEAT_X)"; echo "  reviewer C: $(seat_label $SEAT_C)"; echo "  fixer: $(seat_label $SEAT_F)";;
    sandbox) case "${2:-}" in workspace-write|danger-full-access|read-only) mkdir -p "$(dirname "$SBF")"; echo "$2" > "$SBF"; echo "Codex sandbox set to $2 ($SBF)";; *) echo "usage: agents.sh sandbox workspace-write|danger-full-access|read-only"; exit 2;; esac;;
    *) sed -n 2,13p "$0"; exit 2;;
  esac
fi
