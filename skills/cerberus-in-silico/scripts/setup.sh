#!/bin/bash
# First-use setup, once per machine. The calling agent walks the user through it (SKILL.md, "Setup").
#
#   bash setup.sh                     builds the pipeline's own Python environment if it is missing, then prints the
#                                     three steps, what is ready, and what to ask the user
#   bash setup.sh guide               what to give Cerberus and what it returns
#   bash setup.sh deps                build the pipeline's own Python environment ($CERBERUS_VENV, default
#                                     ~/.claude/cerberus_venv) with python-docx, pyflakes, PyMuPDF, and pandas, scipy,
#                                     scikit-learn for the self-test examples. The user's own Python is not touched.
#   bash setup.sh books [field]       the fields, or the 2-3 starter books of one field (stats econ causal ml bayes
#                                     networks text health), with licence and whether each is installed
#   bash setup.sh languages <python|r|stata|spss|sas ...>     install the official documentation of the languages the user writes
#   bash setup.sh fetch <ID ...>      download catalog books from their official pages and split them into sections
#   bash setup.sh add [<file> [ID] ["citation"]]     add documents of the user's own (PDF, Markdown, text) to the library:
#                                     the named file, or without a file everything in $CERBERUS_BOOKS/inbox/
#   bash setup.sh mode full|lite      save the default mode (one run: certify.sh -m full|lite)
#   bash setup.sh done                mark setup as finished (certify.sh stops reminding)
#
# Step 1: which agents review (agents.sh detect / set). Step 2: the reference library (cards are shipped; books for
# the user's field; the user's own documents). Step 3: how to use it (setup.sh guide). Openly licensed works ship with
# the repository; every other book is downloaded by the user's machine from the publisher's or author's own page.
SK=$(cd "$(dirname "$0")/.." && pwd); . "$SK/scripts/agents.sh"
SK=$(winpath "$SK"); export CERBERUS_BOOKS=$(winpath "${CERBERUS_BOOKS:-$HOME/.claude/reference_books}"); L=$CERBERUS_BOOKS
BL() { "$PYBIN" -X utf8 "$SK/scripts/booklib.py" "$@"; }
save() { mkdir -p "$(dirname "$SETF")"; touch "$SETF"; grep -v "^$1=" "$SETF" > "$SETF.tmp" || true; echo "$1=$2" >> "$SETF.tmp"; mv "$SETF.tmp" "$SETF"; }
get() { sed -n "s/^$1=//p" "$SETF" 2>/dev/null | tail -1; }
ok() { "$PYBIN" -c "import $1" 2>/dev/null; }
# The system this computer runs decides the track of the setup: what is checked, and what the user is told.
system_track() {
  case $SYSTEM in
    macos)   echo "== System: macOS. Track: standard. Nothing further to check.";;
    linux)   echo "== System: Linux. Track: standard."
             echo "  The pipeline is written for Linux as for macOS, but the authors' runs with real models were made on macOS.";;
    wsl)     echo "== System: Linux inside Windows (WSL). Track: standard, with one limit."
             echo "  Programs installed on the Windows side (Stata, SPSS, R for Windows) cannot be started from here. Code in a"
             echo "  language that is not installed inside WSL is reviewed by reading and is not run. TELL THE USER this only if"
             echo "  their code is in such a language.";;
    windows) echo "== System: Windows, in Git Bash. Track: Windows (experimental: not yet run on Windows by the authors)."
             echo "  Shell: Git Bash $(bash --version | head -1 | sed 's/.*version //; s/ .*//') at $(winpath "$BASH")"
             if p=$(base_python); then echo "  Python: $p"
             else echo "  Python: NOT FOUND. TELL THE USER: install Python 3.9 or newer from python.org, tick \"Add python.exe to PATH\" in the installer, restart Claude Code, and say \"set up cerberus\" again. Stop here until that is done."; fi
             echo "  Run every script with the Bash tool (Git Bash), never with PowerShell."
             echo "  AFTER the three steps below and before  setup.sh done , run:  bash $SK/scripts/selftest.sh check"
             echo "  (about a minute, no AI used). CHECK PASSED: go on. CHECK FAILED: show the user the lines it prints and say that"
             echo "  Windows support is experimental. Then offer the other route, WSL (Linux inside Windows):"
             if command -v wsl.exe > /dev/null 2>&1 && wsl.exe -e true > /dev/null 2>&1; then
               echo "  WSL is present on this computer. TELL THE USER: open the WSL terminal (Start menu: Ubuntu), install Claude Code there,"
               echo "  run the install line of the README there, and say \"set up cerberus\" in that Claude Code. Cerberus then runs as on Linux."
             else
               echo "  WSL is not installed here. TELL THE USER it can be installed (PowerShell as administrator:  wsl --install ), after which"
               echo "  Claude Code and Cerberus are installed inside it as on Linux; or they can report the failure and wait for a correction."
             fi
             echo "  Either way, ask them to report what the check printed at https://github.com/lkcao/Cerberus-in-Silico/issues";;
    *)       echo "== System: $(uname -s). Track: none. This system is not supported (macOS, Linux, and Windows with Git Bash are)."
             echo "  TELL THE USER that, and stop."; exit 1;;
  esac; }
case "${1:-status}" in
  guide)
    cat <<TXT
WHAT TO GIVE
  Put these in one folder:
    code    required      the analysis scripts: Python (.py, .ipynb), R (.R, .Rmd, .qmd), Stata (.do, .ado), SPSS (.sps), SAS (.sas)
    data    recommended   the input files the code reads (.csv, .dta, .xlsx, .parquet, ...). With the data, the
                          pipeline runs the code and the reviewers execute their checks; without it, the review is by
                          reading and the certificate says so.
    paper   recommended   the manuscript, its methods section or a pre-analysis plan (PDF, Word, TeX, Markdown, text).
                          It states what the code is meant to estimate, which is what the code is checked against.
                          It is found automatically when its name begins with paper, manuscript, draft, article,
                          methods, prereg, spec or readme, or when it is the only such document in the folder;
                          otherwise pass it with -s.
  Then ask the agent to "run cerberus on <folder>", or run:
    bash $SK/scripts/certify.sh <folder>            (-d DATA_DIR if the data is elsewhere; -s FILE for the paper; -m lite)

WHAT COMES BACK   (in <folder>_certified/; nothing in <folder> is modified)
    certified/       the corrected code: same language, same file names, same inputs and outputs. Every changed
                     place carries a comment that begins with FIX and says what was wrong and what the line does now.
    REPORT.docx      the short audit report: one bullet per change, with the file, the reason and the change.
    METHOD_FIT.docx  one page: a score from 0 to 10 for how well the method suits the data and the research
                     question; when it is clearly unsuitable, the violated assumptions and the alternatives.
    CERTIFICATE.md   who checked what, the verdicts, what was executed, what was not verified, what was set aside
                     as below the materiality threshold, and the decisions left to the author.
    CHANGES.diff     the line-by-line difference between the submitted and the corrected code.
    original/        a read-only copy of the submitted code.
    review/          the working record: findings, check scripts, the fixer's ledger, logs.
    work/, INTAKE.md, SPEC.md   working files of the run; they can be ignored.
  Open REPORT.docx first.
  A run usually takes 10 to 40 minutes. An interrupted run resumes when the same command is run again.

ADDING YOUR OWN REFERENCES   (optional; everything stays on this computer)
    textbooks, papers, manuals, guidelines
                     Put the files (PDF, Markdown or text) in   $L/inbox/
                     and tell the agent "add my documents to cerberus" (or run: bash $SK/scripts/setup.sh add).
                     Each is divided into sections the reviewers can search and cite.
    principle cards  A card you wrote yourself goes in          $L/cards/<method>.md
                     in the format of $SK/prompts/CARDS.md. Check its quotations with:
                     $PYBIN $SK/scripts/booklib.py verify $L/cards/<method>.md
                     Cards in that folder are never overwritten by an update.
TXT
    ;;
  status)
    # the pipeline's own environment is built here, without a question: it is private to Cerberus and leaves the user's Python alone
    if [ "${CERBERUS_NO_AUTO_DEPS:-0}" != 1 ] && [ -z "${_CERB_DEPS_TRIED:-}" ] && ! { ok docx && ok pandas && { ok pymupdf || ok fitz; } && "$PYBIN" -m pyflakes --version > /dev/null 2>&1; }; then
      echo "Building the pipeline's own Python environment in $VENV (once; your own Python is not touched) ..."
      bash "$0" deps || echo "The environment could not be built automatically; see the Environment section below."
      _CERB_DEPS_TRIED=1 exec bash "$0" status
    fi
    system_track
    echo; echo "== Step 1 of 3. Reviewers"
    bash "$SK/scripts/agents.sh" detect
    echo "  WHY TWO FAMILIES. The code is audited by two reviewers that do not see each other's work. Reviewers from two"
    echo "  different model families (for example Claude Code and Codex) share fewer blind spots than two models of one"
    echo "  family, so a second family is recommended. It is not required: with one family the pipeline uses two different"
    echo "  models of it, and the certificate records that. Tell the user both points before asking."
    echo; echo "== Step 2 of 3. Reference library: $L"
    echo "  principle cards: $(ls "$L"/cards/*.md 2>/dev/null | wc -l | tr -d ' ')   works split into sections: $(ls -d "$L"/md/*/ 2>/dev/null | wc -l | tr -d ' ')"
    echo "  The method reviewer checks each statistical method in the code against a principle card: five to ten rules for"
    echo "  the method, each quoted from a textbook with its page. The cards are installed and need no further setup."
    echo "  Books matter only for a method that has no card: in full mode one session reads the relevant sections and writes it."
    BL catalog 2>/dev/null | sed 's/^/  /'
    echo "  ASK THE USER (a) their field; show  setup.sh books <field>  and fetch the starter books they agree to:  setup.sh fetch <ID ...>"
    echo "               (b) the languages they write (infer them from the user's files; ask only if unclear):  setup.sh languages python|r|stata|spss|sas"
    echo "               (c) whether they have documents of their own that the review should follow (a textbook chapter, a method"
    echo "                   paper, a package manual, lab guidelines). They put the files in  $L/inbox/  (or name them), then:  setup.sh add"
    echo "                   Cards they wrote themselves go in  $L/cards/"
    echo "                   The document is split into sections on this machine at no token cost; cards are written from it"
    echo "                   the first time code uses a method it covers (full mode; build_cards.sh writes cards ahead of time for the routed methods)."
    echo; echo "== Step 3 of 3. How to use it"
    echo "  Show the user:  setup.sh guide   (what to put in the folder: code, data and, if possible, the paper; what comes back)"
    echo; echo "== Environment"
    echo "  Python for the pipeline's own scripts: $PYBIN ($("$PYBIN" --version 2>&1))"
    miss=""; ok docx || miss="$miss python-docx"; "$PYBIN" -m pyflakes --version > /dev/null 2>&1 || miss="$miss pyflakes"; { ok pymupdf || ok fitz; } || miss="$miss PyMuPDF"; ok pandas || miss="$miss pandas"
    [ -z "$miss" ] && echo "  python-docx, pyflakes, PyMuPDF, pandas: ok" || echo "  MISSING:$miss  ->  bash $SK/scripts/setup.sh deps"
    echo "  Python that runs the code under review: ${CERT_PYTHON:-$(base_python)} (set CERT_PYTHON to use another one, e.g. a project environment)"
    rs=$(command -v Rscript || ls "/c/Program Files"/R/R-*/bin/Rscript.exe 2>/dev/null | tail -1); [ -n "$rs" ] && echo "  R: $("$rs" --version 2>&1 | head -1)" || echo "  R: not found (needed only to run R code under review)"
    st=$(command -v stata-mp || command -v stata-se || command -v stata || ls /Applications/Stata*/Stata*.app/Contents/MacOS/stata* "/c/Program Files"/Stata*/Stata*-64.exe 2>/dev/null | head -1); echo "  Stata: ${st:-not found (needed only to run Stata code under review)}"
    m=$(saved_mode); echo "  Mode: ${m:-full (default)}. full = two certifiers, up to 3 rounds, books read for a method without a card; lite = one certifier,"
    echo "        up to 2 rounds, no book reading. No question is needed: change it with  setup.sh mode lite , or for one run  certify.sh -m lite"
    echo; echo "== Setup $( [ "$(get SETUP_DONE)" = 1 ] && echo 'finished' || echo 'NOT finished: after the three steps run  setup.sh done') (settings: $SETF)";;
  deps)
    base=$(base_python) || { echo "Python 3.9 or newer was not found: install it from python.org (on Windows, tick \"Add python.exe to PATH\" in the installer)"; exit 1; }
    "$base" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)' || { echo "Python 3.9+ is needed ($base is $("$base" --version 2>&1))"; exit 1; }
    venv_python "$VENV" > /dev/null || "$base" -m venv "$VENV" || { echo "could not create $VENV$([ $SYSTEM = linux ] || [ $SYSTEM = wsl ] && echo ' (on Ubuntu or Debian the venv module is a separate package: sudo apt install python3-venv)')"; exit 1; }; VPY=$(venv_python "$VENV") || { echo "could not create $VENV"; exit 1; }
    "$VPY" -m pip -q install --upgrade pip > /dev/null 2>&1
    "$VPY" -m pip -q install python-docx pyflakes pymupdf pandas || { echo "pip failed for the pipeline's packages (python-docx, pyflakes, PyMuPDF, pandas)"; exit 1; }
    "$VPY" -m pip -q install openpyxl pyarrow pyreadstat || echo "note: openpyxl / pyarrow / pyreadstat not installed; the data profile then skips Excel, Parquet and SPSS files"
    "$VPY" -m pip -q install scipy scikit-learn || echo "note: scipy / scikit-learn not installed; only the Python self-test examples need them"
    echo "environment ready: $VENV ($("$VPY" --version 2>&1)). The pipeline's scripts use it from now on; your own Python is unchanged.";;
  mode)
    case "${2:-}" in full|lite) save CERBERUS_MODE "$2"; echo "default mode: $2 (saved in $SETF; one run can override it with certify.sh -m full|lite; a resumed run keeps the mode it started in)";;
      *) echo "usage: setup.sh mode full|lite     saved: $(saved_mode)"; exit 2;; esac;;
  books) shift; BL catalog "$@";;
  languages)
    shift; [ $# -gt 0 ] || { echo "usage: setup.sh languages python|r|stata|spss|sas ..."; exit 2; }
    ids=$("$PYBIN" - "$SK/scripts/catalog.json" "$@" <<'PY'
import json, sys
c = json.load(open(sys.argv[1], 'rb'))['languages']; out = []
for l in sys.argv[2:]:
    if l.lower() not in c: sys.exit(f'unknown language {l}: choose from {" ".join(c)}')
    out += c[l.lower()]
print(' '.join(out))
PY
    ) || exit 2
    BL fetch ${ids%$'\r'};;        # Python on Windows ends a printed line with a carriage return
  add) shift; mkdir -p "$L/inbox/added"
    if [ $# -gt 0 ]; then BL add "$@"
    else n=0   # no file named: take everything the user dropped into the inbox folder
      for f in "$L"/inbox/*.pdf "$L"/inbox/*.md "$L"/inbox/*.markdown "$L"/inbox/*.txt; do [ -f "$f" ] || continue
        BL add "$f" && mv "$f" "$L/inbox/added/" && n=$((n + 1)); done
      [ $n -gt 0 ] && echo "$n document(s) added from $L/inbox (the originals are now in inbox/added/)" || echo "Nothing to add: put PDF, Markdown or text files in $L/inbox and run this again, or name a file: setup.sh add <file>"
    fi;;
  fetch) shift; [ $# -gt 0 ] || { echo "usage: setup.sh fetch <ID ...>   (IDs: setup.sh books <field>)"; exit 2; }; BL fetch "$@";;
  done) save SETUP_DONE 1; echo "setup finished. Check what the pipeline catches on this machine:  bash $SK/scripts/selftest.sh python   and   bash $SK/scripts/selftest.sh clean";;
  *) sed -n '2,21p' "$0"; exit 2;;
esac
