# Cerberus in Silico: the skill

This folder is the Claude Code skill. `install.sh` in the repository root copies it to `~/.claude/skills/cerberus-in-silico`. For what the skill does, how to install it and how to use it, read the repository's main `README.md`; this file describes the contents of the folder.

## Contents

| Path | Content |
|---|---|
| `SKILL.md` | The instructions Claude Code follows: when to use the skill, the setup conversation, how to start a run, the stages, the settings. |
| `scripts/setup.sh` | First-use setup: builds the skill's own Python environment, reports the available reviewers and the state of the library, adds books and the user's own documents, prints the usage guide. |
| `scripts/certify.sh` | The driver. Runs every stage in order and resumes an interrupted run. |
| `scripts/cert.py` | Every step that needs no model: intake, running the code, comparing outputs, matching methods to cards, the materiality threshold, rerunning check scripts, building each session's packet, the certificate and the report. |
| `scripts/dataprofile.py` | The profile of the input data: repeated identifiers, missing-value codes, merge keys. |
| `scripts/methodfit.py` | The method-fit assessment: the distribution of every input column, the packet for the method-fit session, the check of its output, and the one-page `METHOD_FIT.docx`. |
| `scripts/agents.sh` | Which agent and model fills which seat; detection of installed agents; the Codex sandbox setting. |
| `scripts/booklib.py` | The reference library: splitting works into sections, search, verification of quotations, the catalog, adding documents. |
| `scripts/catalog.json` | The 64 catalog entries: source page, licence, field, and whether the work ships with the repository. |
| `scripts/method_signatures.json` | How each method is recognised in code (function names, commands, patterns). |
| `scripts/build_cards.sh` | Writes principle cards ahead of time for the methods in the route table. |
| `scripts/selftest.sh`, `selftest/` | One study in Python, R and Stata with five planted defects each, a sound version for counting false alarms, and labelled cases for the card-matching test. |
| `prompts/` | The instructions for each model session (auditor, method reader, method-fit reviewer, fixer, certifier), the rules common to all, the sixteen checks, and the card-writing instructions. |
| `docs/DESIGN.md` | The design principles, the evidence for each, the basis of the materiality threshold, and the reference list. |
| `docs/CONSENSUS.md` | The 20 conclusions from 144 papers that the design follows, each with its supporting studies and the evidence against. |
| `docs/LITE.md` | What lite mode omits and when to use full mode instead. |
| `docs/LIBRARY.md` | How works are divided, searched, cited and verified; the terms on which each book is obtained. |
| `docs/TECHNICAL_NOTES.md` | The run folder, exit codes, resuming, environment variables, token usage, how to change the pipeline, known weaknesses. |
| `docs/figures/` | The overview figure and the script that draws it. |

## Output of a run

`certified/` the corrected code, with a `FIX` comment at every change · `REPORT.docx` the short audit report · `METHOD_FIT.docx` the one-page method-fit assessment · `CERTIFICATE.md` the record of the review · `CHANGES.diff` · `original/` a read-only copy of the submitted code · `review/` the working record.

## Limits

A certificate records what was checked and by whom. It is not a proof that no error remains. `docs/TECHNICAL_NOTES.md` lists what no script enforces.
