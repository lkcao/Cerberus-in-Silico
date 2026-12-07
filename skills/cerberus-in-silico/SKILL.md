---
name: cerberus-in-silico
description: Cerberus in Silico — a three-headed review of analysis code. One analysis program in (Python, R, Stata, SPSS or SAS; a file or a small folder), one corrected program out — same language, same inputs, same analytical goal, edited in place with as few changes as possible and a FIX comment at every change — passed independently by reviewers from two different families of coding agent chosen by the user among Claude Code, Codex and Gemini CLI (or, with only one family, two different models of it; a machine with only Claude Code works out of the box), plus a short Word report of the substantive changes. Two modes, full by default and switchable per run or as the saved default - full (two auditors, one of them checking methods against textbook principle cards; books read for methods that have no card; two certifiers) and lite (the same audit, one certifier, one round fewer, no book reading). A bash script drives the stages, not an agent. Use when the user asks for "cerberus", "cerberus lite", "cerberus-lite", "cheap cerberus", "quick cerberus", "three-way review", "tri-panel review", "audit and correct this code" (in any language, e.g. the Chinese request for a three-party joint review of code), "certify this code", "audit and fix this script / do-file / R script / syntax file", "check my analysis code for statistical errors and fix it", "set up cerberus", or hands over an analysis script and wants a corrected, independently checked version back.
---

# Cerberus in Silico

*Two independent auditors, one of them holding the textbook rules, and scripts that rerun every check. Code is certified only when every certifier passes.*

**In:** one folder that holds the analysis code (Python `.py` `.ipynb`, R `.R` `.Rmd` `.qmd`, Stata `.do` `.ado`, SPSS `.sps`, SAS `.sas`; a single file also works; SAS is reviewed by reading, SPSS is executed only when PSPP is installed), the input data the code reads (recommended), and the paper, its methods section or a pre-analysis plan (recommended; PDF, Word, TeX, Markdown or text). The paper is the statement of what the code is meant to estimate.

**Out**, in a new run folder `<folder>_certified/`. Nothing in the submitted folder is modified.
1. `certified/`: the corrected code. Same language, file names, inputs, goal and outputs; only the faulty lines are changed, and every changed place carries a comment `FIX <ID>: <what was wrong and what the line does now>`.
2. `REPORT.docx`: the short audit report. One bullet per change with the file and lines, the reason and the change (and the effect on results for changes that can alter one), then the points left for the author to decide.
3. `CERTIFICATE.md`: who checked what and in which mode, the verdicts, hashes, what was and was not executed, what was not verified, what was set aside as below the materiality threshold, token usage.
4. `CHANGES.diff`, `original/` (a read-only copy of the submitted code) and `review/` (findings, check scripts, the fixer's ledger, logs).

`SK=~/.claude/skills/cerberus-in-silico` below.

## Setup (once per machine, before the first run)

Run `bash $SK/scripts/setup.sh` yourself. It builds the skill's own Python environment if it is missing and prints three steps with what is ready. If its last line says setup is finished and the user did not ask to change anything, state in one line which reviewers are used and go to "How to run it".

### The conversation

**Language.** Speak to the user in the language the user writes in: the setup dialog and its options, progress messages, the summary at the end of a run, error messages and next steps. The scripts print in English; translate what you pass on. The files the pipeline writes (the report, the certificate, the comments in the corrected code) are always in English, so keep file names, verdicts (`CERTIFIED`, `PASS`, `FAIL`) and anything quoted from those files in English, and tell a user who writes in another language that the files are in English.

Many users are social scientists with no technical background. Run every command yourself; never ask the user to type one, and do not mention seats, environments, sandboxes or file formats unless something fails. The user should face one dialog with three multiple-choice questions, each with a recommended answer, and nothing else.

1. **Open with one sentence:** "I will set Cerberus up. It takes a few minutes and three questions; the first option of each is the usual choice." Then run `setup.sh`. Its first lines name the system of this computer and the track that follows from it; do what that block says and do not ask the user about it:
   - *macOS, Linux:* the standard track; nothing further.
   - *Linux inside Windows (WSL):* the standard track. Programs installed on the Windows side (Stata, SPSS) cannot be started from WSL; mention this only if the user's code is in such a language.
   - *Windows:* the scripts run in Git Bash, so use the Bash tool for every command and never PowerShell (if the Bash tool is missing, ask the user to install Git for Windows and restart Claude Code). If the block reports that Python was not found, give the user the one action it names and stop. After step 3, run `selftest.sh check` (about a minute, no AI): on `CHECK PASSED` continue; on `CHECK FAILED` show the user the lines it prints, say that Windows support is experimental, and offer the other route that setup names: WSL (Linux inside Windows), where Cerberus is installed and used as on Linux. Git Bash is always tried first; WSL is only the fallback.
   - *Any other system:* say that it is not supported, and stop.

   If setup reports that no agent is usable, stop before the questions and give the user the one action it names, in plain words: usually "Open the Terminal app (on Windows: Git Bash), type `claude auth login`, press Return and approve in the browser; then tell me and I will continue." (the login of the desktop app does not carry over to the command-line program that the reviewers run in).
2. **Ask the three questions in a single AskUserQuestion call:**
   - *Reviewers.* Only when two or more agent families are usable: "Cerberus has two AI reviewers check your code independently. Reviewers from two different providers overlook fewer of the same errors. I found <A> and <B> on this computer. Which should review?" Options: "<A> and <B> (recommended)", then one option per single family. Do not ask which of the two leads: for Codex and Claude save the default `agents.sh set pair codex claude`, and state the roles only if the user asks. When only one family is usable, do not ask: use it, and tell the user in one sentence that two different models of it will review, that this works, and that adding a second provider later is optional and makes the two reviewers more independent.
   - *Field* (several may be chosen): "What kind of analysis do you mostly do?" Options: "Regression and surveys", "Econometrics and policy evaluation", "Causal inference", "Machine learning" (the user can name another under Other: Bayesian and multilevel models, networks, text, health). Unsure → regression and surveys.
   - *Own documents:* "Do you have reference documents the review should follow, such as a methods chapter or your lab's analysis guidelines?" Options: "No (most users)", "Yes, I will give you the files".
   The user's own choice always takes precedence over a default or a recommendation. If the user has already stated a preference, in the request or under "Other" (particular reviewers or models, particular books, lite mode, no downloads), do not ask that question again and do exactly what was stated; if a stated choice cannot be carried out (an agent that is not installed, a book that needs a subscription), say why and offer the nearest alternative.
3. **Act on the answers without further questions.** Save the reviewers. Fetch the starter books of the chosen fields, and the documentation of the languages you can infer from the user's projects or messages (ask "Python, R, Stata, SPSS or SAS?" only if you cannot tell). Say in one sentence what is being downloaded and from where: free textbooks from their authors' own pages, for the user's own use. If the user has documents, ask for the files and add each.
4. **Close with how to use it, in three sentences:** put the code, the data and, if available, the paper in one folder; say "run cerberus on" that folder; the folder is not modified, and the results (corrected code with a note at every change, a short report, a certificate) appear next to it in 10 to 40 minutes. Then offer, as optional, a test run on a sample study with planted errors (about 20 minutes of model use) to see what Cerberus detects on this machine.

Report failures in plain terms and with the remedy ("Codex is installed but not logged in. Open it once and sign in, or I can continue with Claude alone."). The commands behind each step:

**Step 1. Reviewers.** Reviewers from two different model families share fewer blind spots than two models of one family, so a second family is recommended; one family is sufficient, because the pipeline then uses two different models of it and the certificate records that.
   - **Two or three families usable:** ask which two should review. Offer each available pair. When Codex and Claude are both present, recommend the default: Codex leads (it is the method reviewer, reads the books for a method without a card, and fixes) and Claude is the second reviewer. Save with `agents.sh set pair <LEAD> <SECOND>` (families: `claude`, `codex`, `gemini`); the default is `set pair codex claude`.
   - **Only Claude Code usable:** nothing needs to be saved. The default is two Claude models, `opus` (fixer, reviewer C, reads books) and `sonnet` (reviewer X). Mention that installing Codex or Gemini CLI later and rerunning setup adds the second family. Other models: `agents.sh set single claude <MODEL_1> <MODEL_2>`.
   - **Only Codex or only Gemini:** ask which two different models; `agents.sh set single <A> <MODEL_1> <MODEL_2>` (MODEL_1 also fixes: name the stronger one first). The same model twice is refused, also at different reasoning effort.
   - Any other arrangement: `agents.sh set custom S=… X=… C=… F=…`, each seat `family[:model[:effort]]` (S reads the books for a method that has no card, full mode only; X and C are the reviewers; F is the fixer).
   - **Codex sandbox warning** (printed on cluster nodes with a private per-job `/tmp`; the driver also stops with exit code 5 if a Codex session cannot start its sandbox): ask whether to run on a node with an ordinary `/tmp` or to allow Codex without its sandbox (`agents.sh sandbox danger-full-access`). Never switch the sandbox off without that answer.
   - **No connection** (exit code 9): a session could not reach its server. Tell the user that nothing is wrong with their code, and repeat the same command when the connection is back; the run resumes where it stopped.
   - **Subscription logins only.** Every session runs on the subscription login of its agent (claude.ai for Claude Code, ChatGPT for Codex, a Google account for Gemini CLI). API keys in the environment are hidden from the sessions, and an agent that is logged in only with an API key counts as not logged in. Do not ask the user for an API key. `CERBERUS_ALLOW_API=1` lifts the rule; set it only when the user asks for API billing in so many words.
   - **Login failure** (the driver stops with exit code 8 and names the session): an agent's command-line program is not logged in. Tell the user to open a terminal, start that program (`claude`, `codex` or `gemini`), log in, and repeat the request; the run resumes where it stopped.

**Step 2. Reference library.** Each statistical method in the code is checked against a principle card (five to ten rules for the method, each quoted from a textbook with its page). The 72 cards are installed and need no setup; books are needed only for a method that has no card yet.
   - **Field.** `stats`, `econ`, `causal`, `ml`, `bayes`, `networks`, `text` or `health`. `setup.sh books <field>` lists the starter books of the field with licence and whether each is installed. Fetch the ones the user agrees to with `setup.sh fetch <ID …>`: each is downloaded from its author's or publisher's own page (5–40 MB) and split into section files. Books marked *free, rights reserved* are for the user's own use; books marked *subscription* are listed with the file name to save them under if the user has access. A failed download prints the page to fetch it from by hand.
   - **Languages.** `setup.sh languages python|r|stata|spss|sas` installs the official documentation of each language: for Python, R and Stata, the documentation that the language-semantics cards quote (how each language treats missing values in comparisons, sums and sorts; what its merge does to row counts). The SAS manuals are downloaded from documentation.sas.com. IBM does not permit automated download of the SPSS manuals: the command prints the link to open in a browser and the path at which to save each PDF.
   - **The user's own documents** (a textbook chapter, a method paper, a package manual, lab or journal guidelines). Tell the user the one place to put them: the folder `~/.claude/reference_books/inbox/` (create it and open it for them if they prefer). `setup.sh add` then imports every PDF, Markdown and text file found there and moves the originals to `inbox/added/`; `setup.sh add <file> [ID] ["citation"]` imports a file from anywhere else. A principle card the user wrote goes in `~/.claude/reference_books/cards/<method>.md` (format: `prompts/CARDS.md`; check with `booklib.py verify`). Each document is split into section files on this machine, with no model tokens; it is not uploaded or redistributed. A card is written from it the first time code uses a method it covers (full mode).

**Step 3. How to use it.** `setup.sh guide` prints what to provide and what is returned; give it to the user in your own words, as in point 4 above.

The mode needs no question: full is the default (table below). Mention that `setup.sh mode lite`, or `-m lite` for one run, uses fewer tokens.

`setup.sh` builds the pipeline's own Python environment on its first run (`~/.claude/cerberus_venv`: python-docx, pyflakes, PyMuPDF, pandas and readers for Excel, Parquet and SPSS files). It is private to the skill and does not touch the user's Python; say so in one line. If the build fails (no network, no `venv` module), the Environment section names what is missing and `setup.sh deps` retries. R and Stata are needed only to run code written in them and are not installed by setup. When the three steps are complete, run `setup.sh done` and offer the self-test.

## Modes

| | **full** | **lite** |
|---|---|---|
| Method review | a script picks the principle cards for the methods in the code; auditor C checks the code against them and can open any other card. For a method with no card, one more session reads the books and writes the card | the same, except that a method with no card is only listed as not verified |
| Auditors | two, independent; different families where two are usable | the same |
| Certifiers | two new sessions, both must pass; round 1 re-reads all code | one new session of a model other than the fixer; reviews the diff |
| What can fail a certification | material defects only (the threshold below) | the same |
| Rounds | up to 3 | up to 2 |
| Tokens | reference | fewer: one certifier instead of two, one round fewer, no book reading (saving not measured) |
| For | results that will be published or decided on | routine checks, drafts, large batches |

Order of precedence: a resumed run keeps the mode it started in; then `certify.sh -m full|lite`; then `CERBERUS_MODE`; then the saved default; then full. When the user asks for "lite" or "cheap" for one run, pass `-m lite` and leave the saved default alone; when they say "always", `setup.sh mode lite`. What lite gives up: `docs/LITE.md`. The certificate and the report state the mode.

## How to run it

```bash
SK=~/.claude/skills/cerberus-in-silico
nohup bash $SK/scripts/certify.sh [-m full|lite] [-s SPEC.md] [-d DATA_DIR] [-o OUT_DIR] [-r MAX_ROUNDS] <code file or folder> > certify.log 2>&1 &
```
Run it in the background and wait for the process to exit. A finished stage is skipped when the same command is run again, so an interrupted run resumes. Do not re-audit the code yourself and do not edit `certified/`: the point of the pipeline is that the result was checked by sessions that did not write it.

### What the user sees

The user is waiting for 10 to 40 minutes and may have no technical background. Speak at three moments, in plain words and in the user's language (see **Language** under Setup), and keep stage numbers, seat letters (X, C, S) and file formats out of what you say.

1. **At the start (one message, no question unless something is missing).** The driver prints `WHAT WAS FOUND`: the code files, whether the data and the paper were found, the mode and the results folder. Repeat it to the user in two or three sentences and give the expected time. Ask only when the block says data are `MISSING` or no paper was found: offer to continue as it is, or to wait while the user adds the files to the folder.
2. **During the run (one line per step).** `certify.log` gains one line when each of the four steps begins: `Step 1 of 4 · Prepare`, `Step 2 of 4 · Audit`, `Step 3 of 4 · Fix and verify`, `Step 4 of 4 · Finish`. Pass each on as it appears, for example: "Step 2 of 4: two reviewers are now reading your code independently; this usually takes 5 to 10 minutes." Say nothing else until the next step.
3. **At the end (five lines at most).** The driver prints `RESULT`. Tell the user, in this order: (a) certified, certified with decisions left to them, or not certified; (b) how many changes were made and how many can alter a result, naming the one or two most consequential in a sentence each (from `REPORT.docx` or `review/CHANGES.json`); (c) what is left for them to decide, if anything; (d) that their own files were not modified; (e) the three things to open, in this order: `REPORT.docx`, `certified/`, `CERTIFICATE.md`. Then offer one next step: to walk through the changes one at a time, or, after a lite run that ended *not certified* or listed methods as *not verified*, to repeat it in full mode.

**When the run stops early**, the last lines of `certify.log` begin with `STOPPED` and say what to tell the user. Give the user that one action in plain words (for example: "The Claude command-line program is not logged in. Open the Terminal app, type `claude auth login`, press Return and approve in the browser; then tell me and I will continue.") and resume with the same command afterwards. *Not certified* is a result, not a failure of the tool: say what remains open (the top of `CERTIFICATE.md`) and that the code in `certified/` has not passed the final review.

Give the pipeline the folder that holds the code. Data in that folder is found from the paths in the code (`-d` names another folder). A paper or description in that folder becomes the stated goal automatically when its name begins with `spec`, `paper`, `manuscript`, `draft`, `article`, `methods`, `prereg` or `readme`, or when it is the only PDF, Word or TeX document there; `-s FILE` names one explicitly, and `INTAKE.md` records which file was used. If the folder has neither data nor a description, ask the user for them before starting: a stated goal is the cheapest way to raise reviewer accuracy, and with data the reviewers execute their checks instead of reasoning from the code alone. The certificate states which was the case. If the code needs packages the default `python3` lacks, set `CERT_PYTHON` to the project's interpreter.

## Stages

| # | Stage | Who | Reads | Writes |
|---|---|---|---|---|
| 0 | Intake | script, no tokens | the code | `INTAKE.md`: language, how to run it here, data files named and present or not, static checks; `original/` (read-only), `work/` |
| 0b | Baseline and data profile | script, no tokens | runs the original twice in a private copy of code and data; reads the data files | `BASELINE.md`: does it run, do two runs give the same numbers. `DATA_PROFILE.md`: identifiers that repeat, missing values, values that look like codes for missing (999, -9), whether a shared column is unique on each side of a merge |
| 1 | Method cards | script, no tokens | the functions and commands the code calls (`scripts/method_signatures.json`) | `METHOD_BRIEF.md`: the matching principle cards in full, and the names of every other card in the library |
| 2 | Audit | X ∥ C, each in a private folder the other is not told; X reads forward along the data flow, C backward from each reported number and is the method reviewer | profile, baseline, code, the 16 checks of `CHECKS.md`; C also the cards (and opens any other card whose method it sees, including methods written by hand) | `findings_X.md`, `findings_C.md`: evidence and a named effect on an output for every finding, a `Material:` line for blocking ones, a rerunnable check script per finding where the evidence was a run (`checks/`), the methods table (C), coverage, what was not verified, a verdict |
| 2b | Methods without a card (*full only, and only when C names one*) | one session (S) | at most 3 book sections per method | a new card (reused in every later run), `findings_S.md` with page citations, verified mechanically |
| 2c | Threshold, checks, grouping | script, no tokens | the findings and check scripts | findings of X and C that change no output, or give no evidence, become notes (applied as soon as the audit ends); each check is run on the original and must show its defect; findings on the same lines are grouped (`FINDINGS_MERGED.md`) |
| 3 | Fix | one session | all findings, the grouping, the cards | smallest change per real defect in `work/`, `LEDGER.md`, `CHANGES.json` |
| 3b | Compare and rerun checks | script, no tokens | runs the corrected code, then every reviewer's check on it | `OUTPUT_DIFF_r<k>.md`: every output line whose numbers changed; `CHECKS_r<k>.md`: symptom gone / still present per finding (a check that crashed, contradicted itself or was edited does not count); `blind_r<k>/`: corrected code with the fixer's notes blanked, line numbers kept |
| 4 | Certify | new X ∥ new C. *Lite: one new session* | first the blanked code, its diff, the check results and the output comparison; only then the ledger's rebuttals; last the annotated code | `cert_r<k>_X.md`, `cert_r<k>_C.md`; all PASS = certified; a FAIL goes back to 3 only for a material defect, and stops when a round changes nothing |
| 5 | Finish | script, no tokens | | `certified/`, `REPORT.docx`, `CERTIFICATE.md` (verdicts, mechanical checks, what was not verified, what was set aside below the threshold, author decisions), `CHANGES.diff` |

### The materiality threshold

A finding is **blocking** only when it says which of these it meets, with the old and new value where the evidence shows them: the *sign* of a reported estimate changes; a *conclusion* changes (a test crosses the level the code uses, an interval changes whether it covers the null, what is selected or ranked first changes); a reported estimate or its standard error moves by *10% or more, or by one of its own standard errors*; a number is *not what its label says*; the code *does not run or is not reproducible*. A defect that changes an output but meets none of these is **should-fix**: corrected once in the first round, never a reason for another round, listed on the certificate if left open. What changes no output (style, naming, layout, an equally valid function, speed) is not reported at all. A script applies this to every reviewer's output and records what it set aside; reviewers are told not to run anything only to measure a size. Sign and conclusion are the line reproducibility studies draw ("decision error", Hardwicke 2021; statcheck's gross inconsistency; I4R's same sign and significance); 10% is the line Hardwicke et al. use between a minor and a major numerical discrepancy; at one standard error a 95% interval covers the corrected value only 83% of the time. The two numbers are conventions, not values tuned on this pipeline: `docs/DESIGN.md` gives the basis and its limits.

If every reviewer finds nothing and passes, the code is certified unchanged after stage 2.

## Why it is built this way

The design follows `docs/CONSENSUS.md`: 20 conclusions, each supported by at least two independent measured results among 144 papers from top venues that were read in full (LLM code review, LLMs as judges, human code review, agent teams, errors in research code), with what is contested, and the assumptions of this design that no study has tested. Read it before changing the pipeline. In short:

- **Scripts check what scripts can check.** Baseline runs, the data profile, output comparison, reruns of the reviewers' own checks, grouping of findings and the threshold cost no tokens. An executed check counts only when it is a valid test: it must show the defect on the original, end without error and give one answer (tests that pass can be wrong: UTBoost; EvalPlus).
- **Every finding is a hypothesis until shown,** in both directions. Model reviewers pass defects and also reject sound code; neither error is the rule. So a FAIL needs evidence and a named effect as much as a PASS needs stated coverage.
- **A textbook sentence is evidence only where it applies.** The method reviewer states, for each principle, the fact in this analysis that brings it into force and the line that contradicts it; a matched quotation alone proves nothing about applicability (StatQA; BLADE).
- **Errors are corrected, choices are not.** Code that contradicts its own stated rules or a cited principle is corrected even when N or a number changes; decisions on which competent analysts differ are listed for the author.
- **Only material defects keep the loop running.** Most review comments, human or model, are not about defects (only 14% concerned defects in Bacchelli and Bird's sample), and unfiltered model review is imprecise; the threshold above and the rule that a round which changes nothing ends the run keep cost bounded.
- **Certifiers judge the code before the argument.** Comments and confident rebuttals move model reviewers; certifiers first see the corrected code with the fixer's notes blanked, and open the ledger only after writing their verdicts.
- **Reviewers never talk to each other.** Debate among agents costs more and is not reliably better than independent work. Two reviewers from different families are used because models judge errors like their own more kindly, but how independent their errors are is not known, and the certificate says so.
- **Textbook knowledge is paid for once.** A method's principles are distilled into a card the first time it is met; every later review reads the card only. A script fetches the likely cards, and the reviewer, not the script, decides which methods the code really uses.
- **A script is the coordinator.** Hand-offs are files with fixed names and a verdict line; termination is a rule (all PASS, no progress, or the round limit).
- **Specific checks, not a generic list**: `prompts/CHECKS.md`, 16 documented ways analysis code goes wrong.

## Self-test (once per machine, and after changing models, seats or mode)

`bash $SK/scripts/selftest.sh check` takes about a minute and uses no AI and no subscription: a stand-in agent with fixed answers fills every seat, so the result (`CHECK PASSED` or `CHECK FAILED` with the last lines of the record) shows only whether the pipeline runs on this computer. Run it at the end of setup on Windows, and whenever a run fails for a reason that looks like the computer and not the code.

`bash $SK/scripts/selftest.sh [python|r|stata|clean|all] [-m full|lite]` runs the pipeline on seeded examples and counts. Agreement between reviewers says little about whether they are right; counting planted defects, and counting what is raised on sound code, does.

- `python`, `r`, `stata`: the same small study in each language, five planted defects each (listed in `selftest/<example>/KEY.json`; the Stata one includes a defect only Stata has, a missing value counted as larger than any number). Printed: recall per reviewer, and planted defects still in the code that was certified.
- `clean`: sound code with no planted defect. Every blocking or should-fix finding and every changed line is a false alarm. Expected: none, certified unchanged.

Each example is one full run. Offer `python` (or the user's language) and `clean` after setup. Report the recall line and the false-alarm line to the user; if a planted defect is missed by every reviewer, or sound code is rewritten, say so before certifying anything real. The score matches keywords and patterns: read the findings before trusting it.

## Token economy

- Headless Claude sessions run lean: none of the user's MCP servers, plugins or skills, six tools only. Same model and instructions; base context per turn about 9k tokens instead of about 35k (`CERBERUS_LEAN=0` turns this off).
- Each role gets one packet file (instructions plus all material, 4–12k tokens) instead of opening eight files in eight turns; cost is roughly context × turns.
- Stages 0, 0b, 1, 2c, 3b and 5 and the threshold use no tokens. Textbook principles are read once per method; later runs read the card. Later certification rounds read only what changed.
- Lite mode is the cheaper setting; within full mode nothing further is cut, because it would cost accuracy: cheaper models in reviewer seats, one reviewer instead of two, skipping the full read in certification round 1.

## What "certified" means, and its limits

Certified = each certifier, a new session that did not write the corrections (two in full mode, one in lite), ended with PASS on the corrected code: every finding closed, every change accounted for, no change to inputs, goal or outputs, no new defect found. When both auditors pass with no finding, the code is certified unchanged and no certifier is run; the certificate says so. It is a record of independent checks, not a proof that no error remains; say so to the user. The certificate states the mode, which agents sat where, whether the reviewers were two families or two models of one, and whether the code was executed. Python runs directly; R and Stata are found on the PATH, in `/Applications` on a Mac, or through `module load` on a cluster; SPSS syntax is reviewed by reading only unless PSPP is installed; SAS code is reviewed by reading only. A defect whose correction would change the estimand, the sample, the outcome or the identification strategy is never "fixed": it is reported as an author decision with the options. Gemini CLI support is implemented from its documented command line and has not been run by the authors: run the self-test before relying on it.

## Settings (environment)

Seats and models: `scripts/agents.sh` · mode: `setup.sh mode`, `-m`, `CERBERUS_MODE` · `CERBERUS_CLAUDE_MODEL_1`, `CERBERUS_CLAUDE_MODEL_2` (the two models of the Claude-only default) · `CERT_PYTHON` (Python that runs the code under review) · `CERBERUS_PY` (Python for the pipeline's own scripts; default the setup environment `~/.claude/cerberus_venv`) · `CODEX_SANDBOX` · `CERBERUS_LEAN=0` · `CERT_NO_RUN=1` (the driver executes nothing) · `CERT_ENTRY` (entry file when several) · `CERT_RUN_TIMEOUT` (seconds, default 900) · `CERT_COPY_LIMIT_GB` (default 2) · `CERT_SKIP_METHOD=1` (the auditors receive no principle cards and stage 2b is skipped) · `CERBERUS_BOOKS` library path · `CODEX_BIN`, `CLAUDE_BIN`, `GEMINI_BIN`. Saved choices: `~/.claude/cerberus_agents.env`, `~/.claude/cerberus_setup.env`.

## Files

`scripts/setup.sh` setup (status, environment, mode, books, languages) · `scripts/certify.sh` the driver · `scripts/agents.sh` seats, detection, sandbox setting · `scripts/platform.sh` what differs between macOS, Linux and Windows · `scripts/cert.py` intake, card matching, threshold, check reruns, diff, certificate, Word report, self-test score · `scripts/dataprofile.py` the input-data profile · `scripts/method_signatures.json` how methods are recognised in code (`cert.py cardmatch-test` measures it) · `scripts/booklib.py` library tool (`catalog`, `fetch`, `build`, `find`, `verify`, `cards`) · `scripts/catalog.json` the book list: source page, licence, field · `scripts/build_cards.sh` writes principle cards ahead of time · `scripts/selftest.sh`, `selftest/` seeded examples · `docs/DESIGN.md` design philosophy and references · `docs/CONSENSUS.md` the literature synthesis, conclusion by conclusion · `docs/LITE.md` what lite mode drops · `docs/LIBRARY.md` how the textbooks are used, the book list and terms · `docs/TECHNICAL_NOTES.md` run folder, exit codes, environment, cost, how to change things · `prompts/CHECKS.md` the 16 checks · `prompts/COMMON.md`, `AUDITOR.md`, `METHODS.md`, `FIXER.md`, `CERTIFIER.md`, `CERTIFIER_LITE.md`, `CARDS.md`.

## Reference library

`$CERBERUS_BOOKS` (default `~/.claude/reference_books`), built and searched with `scripts/booklib.py`:
- `cards/` principle cards: five to ten cited principles per method, plus the language-semantics cards (missing values; merges and joins) that every audit reads. Shipped with the repository; others are written the first time a method is met, and all are reused in later runs.
- `md/<work>/<nnn>_<section>.md`: one Markdown file per section (median 2–5k tokens) with `<!-- p.N -->` page markers; `index/<work>.md`; `INDEX.md`; `METHOD_ROUTES.md` (method → the sections that govern it); `LIBRARY_GAPS.md`; `pdf/` the source files fetched or added on this machine.
- **What is shipped.** The repository ships the section files of 20 openly licensed works whose licence allows adapted copies to be redistributed (causal-inference and econometrics texts, *Journal of Statistical Software* papers, the R manuals, the pandas, scikit-learn, NumPy, statsmodels, Python and dplyr documentation); `reference_books/md/NOTICE.md` gives sources and licences. The other 44 of the 64 titles in `scripts/catalog.json` are fetched to the user's machine from their official pages with `booklib.py fetch <ID …>`: *open* titles under a no-derivatives licence, *free* titles whose rights are reserved, and *subscription* titles for which the user supplies the file.
- **The user's own documents.** `booklib.py add <file> [ID] ["citation"]` (or `setup.sh add`) splits a PDF, Markdown or text file into section files and indexes it. It is recorded in `local_documents.json` and stays on the machine.
- `booklib.py find "<term>" -n 8` ranks section files for a method; `booklib.py verify <file>` checks that every quoted principle is on the cited page. A quotation from a book that is not installed is accepted only when it stands word for word in a card, and is counted separately. Neither command uses tokens.
- With `CERT_SKIP_METHOD=1` no method is checked against a card, and the certificate says so.

Headless sessions run with permission prompts off and are told to write only inside the run folder (and cards in the library); run the pipeline on a copy of the code, which is what the driver does.
