#!/bin/bash
# What differs between operating systems, in one place. Sourced by the other scripts.
# On Windows the scripts run in Git Bash, the shell that Claude Code itself uses there (it comes with Git for Windows).
case "$(uname -s 2>/dev/null)" in MINGW*|MSYS*|CYGWIN*) WIN=1;; *) WIN=0;; esac

# winpath <path>: on Windows the form C:/Users/..., which bash, Python and the agents' own programs all accept
# (the Git Bash form /c/Users/... is understood by bash alone). Elsewhere the path is returned as it is.
winpath() { if [ $WIN = 1 ] && command -v cygpath > /dev/null 2>&1; then cygpath -m "$1"; else echo "$1"; fi; }

# base_python: the first Python 3.9+ that really starts. On Windows "python3" can be a shortcut that opens the
# Microsoft Store instead of running Python, so a name on the PATH is not enough.
base_python() { local p
  for p in python3 python py; do
    command -v $p > /dev/null 2>&1 && $p -c 'import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)' > /dev/null 2>&1 && { command -v $p; return 0; }
  done; return 1; }

# venv_python <environment folder>: its interpreter (bin/python on macOS and Linux, Scripts/python.exe on Windows)
venv_python() { if [ -x "$1/bin/python" ]; then echo "$1/bin/python"; elif [ -x "$1/Scripts/python.exe" ]; then echo "$1/Scripts/python.exe"; else return 1; fi; }

# no_pathconv <command ...>: run a program without Git Bash rewriting its arguments. Git Bash turns an argument that
# looks like a Unix path into a Windows path; applied to a prompt or to Stata's /e switch, that corrupts it.
no_pathconv() { if [ $WIN = 1 ]; then MSYS_NO_PATHCONV=1 MSYS2_ARG_CONV_EXCL='*' "$@"; else "$@"; fi; }
