# Technical notes

Practical knowledge about running, debugging and changing the pipeline: points that are not evident from the code that are not obvious from reading the code. For why the pipeline is built as it is, see `DESIGN.md`; for the evidence, `CONSENSUS.md`; for the textbooks, `LIBRARY.md`.

## 1. Anatomy of a run folder

```
<out>/
  original/            the submitted code, read-only, never touched again
  work/                the code being corrected; read-only while certifiers judge it
  certified/           copy of work/ at the end (only meaningful if the certificate says CERTIFIED)
  INTAKE.md  SPEC.md   what was submitted, how to run it here, which data files it names
  CERTIFICATE.md       the record: status, verdicts, mechanical checks, unverified items, author decisions, cost
  REPORT.docx          substantive changes for a human reader
  METHOD_FIT.docx      one page: how well the method suits the data and the research question (advisory)
  CHANGES.diff         original -> certified, line by line
  .lock.d/             held while a driver is running in this folder (holds its process id)
  review/
    intake.json  SEATS.txt  MODE.txt       facts fixed at intake; which agent sat where; the mode
    BASELINE.md  DATA_PROFILE.md           original run twice, outputs compared; facts about the input data files
    METHOD_BRIEF.md  cards_matched.json    principle cards matched to the code by cert.py cardmatch
    DATA_SHAPE.md  METHOD_FIT.md  fit/     distributions of the input columns; the method-fit assessment; its scratch folder
    findings_X.md  findings_C.md           audit findings (after the threshold script); findings_S.md only when stage 2b ran
    scratch_X/  scratch_C/                 each auditor's private folder (random name while the audit runs), moved here afterwards
    checks/  checks_r<k>.json  CHECKS_r<k>.md        reviewers' check scripts and their reruns (r0 = on the original)
    FINDINGS_MERGED.md                     findings grouped by place, for the fixer
    citations_S.txt                        result of the quotation check
    LEDGER.md  CHANGES.json                written by the fixer, per round
    work_r<k>/  work_r<k>.sha              snapshot and hash of the code judged in round k
    diff_r<k>.diff  blind_r<k>/  blind_r<k>.diff  LEDGER_STATUS_r<k>.md   what certifiers are given
    OUTPUT_DIFF_r<k>.md  (.full.diff)      corrected run vs original run
    cert_r<k>_X.md  cert_r<k>_C.md         certifier reports
    packet_<role>[_r<k>].md                the single file each session is told to read
    runs/<tag>/  runs/<tag>.status         private copies in which the driver executed the code
    scratch_X<k>/  scratch_C<k>/           certifiers' scratch folders, round k
    logs/                                  driver.log, one .json or .log per session
```

`review/logs/driver.log` is the first place to look: one line per stage with the time.

## 2. Exit codes of `certify.sh`

| Code | Meaning | What to do |
|---|---|---|
| 0 | certified (possibly "with open author decisions") | read `CERTIFICATE.md` and `REPORT.docx` |
| 1 | a stage failed (a session produced no acceptable output, a snapshot failed) | `driver.log` names the stage; rerun the same command to resume |
| 2 | wrong usage | see the header of `certify.sh` |
| 3 | not certified: no PASS from every certifier within the round limit, or a round made no progress | read the last `cert_r<k>_*.md`; the open items are there |
| 4 | agent setup needed (no saved choice and Claude Code is not usable, or seats X and C are the same model, or a seat's program is not installed) | `agents.sh detect`, ask the user, `agents.sh set …` |
| 5 | Codex sandbox cannot start on this machine | ask the user; see section 4 |
| 6 | another driver holds this run folder | wait, or use another `-o` |
| 7 | the submitted file changed since the folder was created | new version, new folder |
| 9 | a session could not reach its server (no connection, or the service was down) | check the connection; rerun the same command |
| 8 | an agent's command-line program is not logged in with a subscription account | the user logs in (`claude auth login`, or `codex` / `gemini` in a terminal); rerun the same command |

## 3. Resuming, and what counts as done

A stage is skipped on rerun only if its output passes the same test the driver applies the first time, not merely because a file exists:

- a reviewer file counts when its last `Verdict:` line is exactly `Verdict: PASS` or `Verdict: FAIL`, and, for a PASS, when `cert.py gate` finds every required section (coverage, executed, unverified, an evidence line on each finding, no open finding of its own, the 16 check answers for auditors). A FAIL is accepted as it stands.
- a fix round counts when `LEDGER.md` has the line `Round <k> done` and `CHANGES.json` is valid JSON. Completing a fix round deletes any certifier report of that round.
- the snapshot, stripped copy, run and output comparison of a round are redone whenever the round is not yet certified.

To redo a stage by hand, delete its output file and rerun. To start over, use a new `-o`.

Do not edit `certify.sh` while a run is in progress: bash reads a script as it executes it, and an edit can change the behaviour of the running driver. Edit a copy and move it into place (`mv`), or wait. Python scripts and prompts are read at each use, so an edit takes effect at the next stage of a running job; avoid that too.

## 4. Environment notes

- **macOS.** The driver runs on the system bash (3.2): no `flock` (a lock directory `.lock.d` in the run folder holding the driver's pid is used on every platform), no `findmnt`, no reliance on GNU options. Stata is found in `/Applications/Stata*/`. Homebrew's Python refuses `pip install` outside an environment, which is why `setup.sh deps` builds `~/.claude/cerberus_venv` for the pipeline's own scripts.
- **Windows (experimental; not yet run on Windows by the authors).** The scripts run in Git Bash, the shell Claude Code uses on Windows. `scripts/platform.sh` holds what differs: paths are passed in the form `C:/Users/...`, which bash, Python and the agents all accept; Python is found by trying `python3`, `python` and `py` until one starts (the name `python3` can be a shortcut to the Microsoft Store); the setup environment keeps its interpreter in `Scripts/python.exe`; agent sessions and Stata are started with Git Bash's rewriting of arguments switched off, because it would alter prompts and Stata's `/e` switch. `cert.py` runs in UTF-8 mode, so the pipeline's files are UTF-8 while the code under review still runs with the user's own settings, and it prints and writes lines that end with a line feed alone, because the driver reads its output back in bash, where a carriage return would become part of the value; it calls `bash` and `diff` by full path (the bare name `bash` can start the WSL launcher), compares files ignoring the carriage return at line ends, decodes program output as UTF-8 and otherwise in the regional encoding, and ends a run that exceeds its time limit with `taskkill`. R and Stata are looked for under `C:/Program Files` when they are not on the PATH; Stata runs in batch with `/e`. Not verified on Windows: the Codex sandbox (`workspace-write`), whether Git Bash waits for Stata to finish, and long paths. `selftest.sh check` exercises every step with a stand-in agent and no AI. `setup.sh` prints the system first (`macos`, `linux`, `wsl`, `windows`, or unsupported) and the track that follows from it; on Windows the track ends with that check. Git Bash is always the first route on Windows; when the check fails, setup names the fallback, which is to install Claude Code and Cerberus inside WSL and use them as on Linux. The Windows branches of the shell scripts and of `cert.py` were exercised on macOS by forcing the system name, which shows that they run, not that Windows behaves as assumed.
- **Two Pythons.** `CERBERUS_PY` (default: the setup environment, else `python3`) runs `cert.py` and `booklib.py`. `CERT_PYTHON` (default: `python3` on the PATH) runs the code under review, so that the analysis sees the packages its author has.
- **Only Claude Code installed.** With nothing saved, the seats default to two Claude models (`CERBERUS_CLAUDE_MODEL_1`, default opus: fixer, reviewer C, and S when stage 2b runs; `CERBERUS_CLAUDE_MODEL_2`, default sonnet: reviewer X) and the certificate records that the reviewers are two models of one family.

**Subscription logins only.** `agents.sh` starts every agent session with `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, `OPENAI_API_KEY`, `CODEX_API_KEY`, `GEMINI_API_KEY` and `GOOGLE_API_KEY` removed from its environment, and counts an agent as usable only when it reports a subscription login (`"authMethod": "claude.ai"` for Claude Code, `Logged in using ChatGPT` for Codex, stored Google credentials for Gemini CLI). A run therefore draws on the plan and is never billed per token. `CERBERUS_ALLOW_API=1` restores the use of API keys for a user who has API access only. `agents.sh detect` prints which rule is in force.

**Codex sandbox on cluster nodes.** Codex confines its commands with `bwrap`. On Slurm nodes where `/tmp` is a private per-job mount, the sandbox cannot create its directory and every command fails with `bwrap: Can't mkdir parents for … Permission denied`. Setting `TMPDIR` or `XDG_RUNTIME_DIR` does not help. `agents.sh detect` warns when it sees this kind of mount; the driver recognises the error, stops with exit code 5, and does not retry. The choices are a node with an ordinary `/tmp` (a login node) or `agents.sh sandbox danger-full-access`, which removes the confinement. That is the user's decision and is saved in `~/.claude/cerberus_agents.env.sandbox`.

**Headless Claude sessions run without permission prompts** (`--permission-mode bypassPermissions`). They are told to write only in the run folder and to the cards directory; nothing enforces it. Run the pipeline on a copy of the code (the driver makes one) and not as a privileged user.

**Gemini CLI.** Sessions are started as `gemini -m <model> --yolo -p <prompt>` in the run folder (`--include-directories` for the library when Gemini sits in seat S). This follows the CLI's documented options and has not been run by the authors; the Codex-specific notes above (sandbox, token reporting) do not apply to it, and the certificate's cost table has no entry for Gemini sessions.

**Lean sessions.** By default the driver starts Claude with `--strict-mcp-config --mcp-config <empty> --disable-slash-commands --tools "Bash,Read,Write,Edit,Grep,Glob"`. Measured on one machine in December 2026: the context a session re-reads on every turn falls from about 35,500 tokens to about 9,300 on a machine with many MCP servers and plugins installed. `--tools` takes every word after it, so the prompt must come before it on the command line. `--bare` would be leaner still but accepts only API-key authentication. `CERBERUS_LEAN=0` restores the full environment; an older CLI without these flags is detected and run without them.

**Interpreters.** Python code under review runs with `CERT_PYTHON`, else the first `python3` on `PATH`. R and Stata are looked for on `PATH` and then through `module load r` / `module load stata`; the command that worked is written into `INTAKE.md` for the agents. Stata is run in batch mode (`-b do`), which writes `<name>.log` in the working directory; the driver treats a line `r(<n>);` in that log as a failed run. SPSS syntax is not executed unless PSPP is on `PATH`, and PSPP is only a subset of SPSS. Notebooks and R Markdown are reviewed by reading; the driver does not execute them.

## 5. What the driver executes, and its limits

The driver runs the code itself at least twice: the original twice (baseline) and the corrected code once per round. Each run is in a private directory under `review/runs/`: the code is copied there, together with every non-code file from the code's folder and from `-d`, up to `CERT_COPY_LIMIT_GB` (default 2). Above that limit the driver runs nothing and says so, because it will not execute code against data it cannot copy.

- It is a copy, not a sandbox: a program that writes to an absolute path writes there.
- A single entry file is needed. With several code files the driver looks for `main`, `master`, `run_all`, `run`, `make` or `analysis`; otherwise set `CERT_ENTRY`.
- Time limit `CERT_RUN_TIMEOUT` (default 900 s); the whole process group is killed at the limit.
- The comparison covers what the program printed, text files it wrote (under 5 MB, line by line) and other files it wrote (by size and hash). Dates, times, durations and long paths are masked inside lines. A changed number in a file the program wrote outside its folder is not seen. Identical outputs say nothing about a defect that the supplied data do not exercise.
- `CERT_NO_RUN=1` switches all driver execution off; reviewers can still run code themselves.

Reviewers also execute code, in their own scratch folders, to produce evidence. When data are absent they may build small synthetic inputs and must say so.

## 6. Usage: where the tokens go

Dollar figures in this section and in certificates are the Claude CLI's `total_cost_usd`: the price of the session at API list rates. With a subscription login (claude.ai, ChatGPT) no such amount is billed; the sessions draw on the plan's usage limits. The figures are kept because they are a common measure of how much a session consumes.

Measured figures for the current pipeline are in section 10. What lowers usage without touching accuracy: lean sessions (section 4); one packet per role, so that a session reads one 4–12 thousand token file instead of opening eight files in eight turns; an instruction to put independent operations in one turn; script stages that use no model (intake, baseline and data profile, card matching, threshold and check reruns, comparison, finish); principle cards built ahead of time (a method's book sections are read once); a script check of the fixer's bookkeeping before any certifier is started; certifiers told to put wording corrections in notes rather than fail the round; certification rounds after the first read only what changed.

What would lower it further and was not done because it trades accuracy: cheaper models in reviewer seats; one auditor instead of two; skipping the full read in the first certification round.

The certificate includes a usage table per session. Codex reports tokens only; Gemini sessions are not listed.

## 7. The self-test

`scripts/selftest.sh [python|r|stata|clean|all] [-m full|lite]` runs the whole pipeline on seeded examples built on one small study (`selftest/data/`: 600 patients, a visits table with several rows per patient and none for 128 of them, twelve biomarkers of which one is real).

- `selftest/python`, `selftest/r`: five planted defects each (a one-to-many merge analysed as one row per patient; a sentinel age of 999 averaged and modelled as an age; scaling and feature selection before the train/test split; an unseeded split; twelve tests with only the significant ones printed).
- `selftest/stata`: the merge, the sentinel, the twelve tests, a logit fitted on all patients and then scored on its own "hold-out" (Stata starts every session from the same seed, so an unseeded split is not a defect that shows there), and one defect that exists only in Stata: `generate high_cost = visit_cost > 500` counts patients with no visit as high cost, because a missing value is larger than any number.
- `selftest/clean`: the Python analysis written soundly (sentinel recoded, costs aggregated before a validated one-to-one merge, all twelve tests shown with Holm adjustment, preprocessing inside a pipeline fitted on the training part, a fixed seed). No planted defect.

For the seeded examples the scorer (`cert.py selftest`) prints recall per reviewer, the planted defects still present in the certified code (false certification), and the number of findings that match no planted defect. For the clean example it prints the false alarms (every blocking or should-fix finding) and the lines of sound code that were changed; the expected result is none and certified unchanged. Each run writes `selftest_score.json`; `all` ends with one summary line per example.

The score is by keyword and line proximity in findings, and by pattern in the corrected code. It is an indication. A defect can be reported in words the pattern misses, or "fixed" in a way the pattern does not recognise; a finding on the clean example can be a fair point the authors of the example missed. Read the findings when a score is unexpected. Four small examples say little about recall in general: they show that the installation works in each language, that the reviewers on this machine are not blind to textbook-level errors, and whether they invent defects in sound code. Run it after setup and after changing seats, models or mode.

## 8. Changing the pipeline

- **Prompts** (`prompts/*.md`) are concatenated into packets by `cert.py packet`. `<SKILL>` in a prompt is replaced by the skill's path. A reviewer's output must keep the section names that `cert.py gate` looks for: `### <ID> [blocking|should-fix|note] file:line`, `Evidence:`, `Checks:` (auditors, items 1–16), `Coverage:`, `Executed:`, `Unverified:`, and the exact last line `Verdict: PASS` or `Verdict: FAIL`. Change the prompt and the gate together.
- **A new language**: add its extension to `LANG`, `LANG_EXT` and `LANG_BOOKS` in `cert.py`, its comment syntax to `strip_comments()`, its interpreter to `runchecks()`, a way to run it in `intake()` and `run()`, its comment syntax to the FIX-comment pattern in `blind()`, and its common traps to `prompts/AUDITOR.md`.
- **A new check**: add it to `prompts/CHECKS.md` with a source, and raise the count (16) in `gate()` and in the auditor prompt.
- **Seats**: `agents.sh set pair <LEAD> <SECOND>` (two families out of claude, codex, gemini; the first leads: reviewer C with the principle cards, seat S and the fixer; the second is reviewer X; the default with Codex and Claude present is `set pair codex claude`), `set single <A> <MODEL_1> <MODEL_2>` (one family, two different models), or `set custom S=… X=… C=… F=…`, each seat `family[:model[:effort]]`. Seats X and C must differ in family or in model; a different reasoning effort alone is refused. Whatever is chosen is written into the certificate. To add another agent, add a branch to `seat_run` and to `_ok` in `agents.sh` and a label in `seats()` in `cert.py`.
- After any change, run the self-test, and prefer a change that a script enforces to one that a prompt requests (section 9 below lists what is still only asked).

## 9. Known weaknesses

- Nothing verifies that a reviewer read every line, that its check answers are true, or that a certifier wrote its verdicts before opening the fixer's explanations. All sessions can read the whole run folder; separation between reviewers is by instruction.
- The driver reruns only the check scripts in `review/checks/` (`cert.py runchecks`). Other evidence in the scratch folders is not rerun by the driver; the fixer and the certifiers are told to rerun it.
- The method review depends on the library. A method the books do not cover gets no cited principle, and a card can be wrong in a way the quotation check cannot see (a true sentence applied to the wrong situation).
- Long programs: the driver does not split work across sessions; the auditors are told to go step by step. Above roughly 1,500 lines expect weaker coverage and consider certifying the program in parts.
- Two reviewers from two vendors share training data and habits. Their agreement is weaker evidence than it looks.
- Testing with real models is limited to the Python self-test in full mode (see the last section). Lite mode, the R and Stata examples, SPSS and SAS code, a second round, single-family seats, Gemini seats and multi-file projects are implemented and have not been run with real models. One study is not an estimate of recall.

## 10. What has been tested

- **Card matching.** `cert.py cardmatch` recognises methods from `scripts/method_signatures.json` (function calls, Stata commands, code patterns; names and strings alone are weak evidence and give no card). Measured with `cert.py cardmatch-test`: on the author's 40 cases 1.00 / 1.00 (recall / precision; tuned on them, so not an accuracy figure); on a first blind set of 45 ordinary scripts 0.93 / 0.78 at first run; on a second blind set of 36 scripts written to avoid the listed names (unlisted packages, hand-written methods) 0.66 / 0.76 at first run. After general corrections the same sets give 1.00 / 0.97 and 0.79 / 0.78, which are no longer blind. Conclusion: the script is a pre-fetch, not the judge. Auditor C receives the names of all other cards and is told to open the card of any method it sees, including hand-written ones. Whether C does this well has not been measured with a real model.
- **Data profile, check reruns, grouping, private auditor folders, materiality threshold, no-progress stop**: each exercised end to end with a mock agent (it writes findings, check scripts, a fix and certifier reports; no model is called) in both modes, including resume. Unit cases: a check that crashes after printing its answer, prints both answers, or was edited after the audit is not counted; a finding with no evidence or no effect on an output becomes a note; a certifier's FAIL resting only on below-threshold items counts as PASS and says so in the file.
- **Tested with real models** (7 December 2026, Python self-test, full mode, one round each; Codex gpt-6-astra, Claude Code default model):
  - *Default seats (Codex: C, S, fixer; Claude: X).* 19 minutes. Recall 5/5 for each auditor; 9 findings, 8 check scripts, all 8 showed the defect on the original and none on the corrected code; 28 changed lines; both certifiers PASS; no planted defect left. Claude sessions: 2.08 million input tokens (cache included), 4.04 USD at API list prices. Codex sessions: 0.23 million tokens.
  - *Default seats, repeated after the prompts and the progress messages were revised.* About 25 minutes of pipeline time (the run was interrupted by a network outage during the audit and resumed). Recall 4/5 for each auditor; 9 findings, 9 check scripts, all 9 showed the defect on the original and none on the corrected code; 25 changed lines; both certifiers PASS in one round. The multiple-testing defect was examined by both auditors and both certifiers and not reported: only one of the twelve tests is significant and it remains so after a Bonferroni correction, so no printed line changes. It remained in the certified code. In this run the `multiple_testing` card was matched but fell outside the eight cards given to the reviewers (the new `anova_f_test_group_means` card ranked above it); auditor C opened it from the library. The limit has since been raised to ten. Claude sessions: 2.19 million input tokens, 4.35 USD at API list prices. Codex sessions: 0.20 million tokens.
  - *Seats reversed (Claude: C, S, fixer; Codex: X).* About 38 minutes including stage 2b. Recall 5/5 (X 5, C 5, S 2); 40 changed lines; both certifiers PASS, one after a second session. The multiple-testing defect was not corrected: it was carried as a note that changes no printed number and appears as such on the certificate. Claude sessions: 6.87 million input tokens, 11.75 USD at API list prices. Codex sessions: 0.11 million tokens.
  - *Sound code, default seats.* 5.5 minutes, two sessions. Both auditors executed the code and ended with PASS; 0 blocking or should-fix findings, 0 changed lines; certified unchanged without a fix or certification stage. Claude session: 0.38 million input tokens, 1.13 USD at API list prices. Codex session: 0.06 million tokens.
- **Not tested with real models**: lite mode, the R and Stata examples, SPSS and SAS code, a run that needs a second round, single-family seats and Gemini seats.
- **Languages and card matching.** Card matching and the two language-semantics cards cover Python, R and Stata. SPSS syntax is matched with the Stata command rules. SAS code is not matched by script: auditor C receives the list of all cards and opens those whose methods it sees in the code.
- The private auditor folders hide each auditor's work in progress by an unpredictable name. They are not an access control: a session that lists `review/` can find the other folder.
