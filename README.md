<p align="center"><img src="assets/logo.png" alt="Cerberus in Silico" width="260"></p>

# Cerberus in Silico

**Auditing and correcting statistical and computational code for the social sciences.**

Most errors in analysis code do not cause a crash, yet they can change the substantive findings of a study. A missing-value code is treated as a number, a merge duplicates rows, a standard error ignores clustering, a model is evaluated on its own training data, a method is applied where its assumptions do not hold. The code runs, the table prints, and the number goes into the paper. Cerberus in Silico is built to find such errors before a reviewer, a reader or a replicator does.

It is a skill for Claude Code. It takes the analysis code behind a study, has two independent AI reviewers audit it, corrects the errors they can demonstrate, and has the corrected code checked again by reviewers that did not write the corrections. You receive the corrected code with a comment at every change, a short report of what was changed and why, and a certificate that records what was and was not checked. Your own files are never modified.

It is designed to be simple to use, and it requires no programming. You install it with one command and answer three multiple-choice questions, once. After that you put your code, data and paper in a folder and say *run cerberus on* that folder. A run takes 10 to 40 minutes and reports its progress in plain language, so it fits comfortably before a submission, a revision or the release of a replication package.

It works with the languages in common use for quantitative research: Python, R, Stata, SPSS and SAS. Python, R and Stata code is also executed during the review when the language is installed; SPSS syntax is executed when PSPP is installed, and SAS code is reviewed by reading.

> **Non-commercial and academic.** The project is developed and shared for research and teaching only. Nothing in it is sold, and no revenue is derived from it.

<p align="center"><img src="skills/cerberus-in-silico/docs/figures/pipeline.png" alt="The pipeline in four phases: prepare, audit, fix and verify, finish" width="100%"></p>

<p align="center"><em>Overview of a run. Scripts (grey) prepare the run and perform every check that needs no model; model sessions (lavender) audit, fix and certify; dashed boxes exist in full mode only. Only a material defect starts another round.</em></p>

## Quick start

You need [Claude Code](https://claude.com/claude-code). The first step is the only one typed in a terminal; everything after it is ordinary conversation.

**1. Install** (once). In a terminal:

```bash
git clone https://github.com/lkcao/Cerberus-in-Silico.git && bash Cerberus-in-Silico/install.sh
```

On Windows, type the same line in **Git Bash** (it is installed with [Git for Windows](https://git-scm.com/download/win), which Claude Code uses on Windows), not in PowerShell. Setup recognises the system of the computer (macOS, Linux, Linux inside Windows, or Windows) and follows the steps for it. Windows support is new and has not yet been run on a Windows computer by the authors; see [Requirements](#requirements).

**2. Set up** (once). Open Claude Code and say:

> set up cerberus

Setup installs what the skill needs and asks three short questions: which AI reviewers to use, which field you work in, and whether you have reference documents of your own. If you are unsure, accept the defaults.

**3. Use.** Put your code, your data and, if you have it, your paper in one folder. Then say:

> run cerberus on ~/projects/my_study

A run usually takes 10 to 40 minutes, and you are told when each of its four steps begins. Your folder is not modified; the results appear next to it in `my_study_certified/`.

## What you provide and what you receive

| You provide, in one folder | Status | Content |
|---|---|---|
| **Code** | required | The analysis scripts: Python (`.py`, `.ipynb`), R (`.R`, `.Rmd`, `.qmd`), Stata (`.do`, `.ado`), SPSS (`.sps`), SAS (`.sas`). |
| **Data** | recommended | The input files the code reads (`.csv`, `.dta`, `.xlsx`, `.parquet`, …). With the data, the code is executed and every reviewer check is run. Without it, the review is by reading, and the certificate says so. |
| **Paper** | recommended | The manuscript, its methods section or a pre-analysis plan (PDF, Word, TeX, Markdown or text). It states what the code is meant to estimate, and the code is checked against that statement. |

| You receive, in `<folder>_certified/` | |
|---|---|
| `certified/` | The corrected code: same language, file names, inputs and outputs. Only faulty lines are changed, and each changed place carries a comment beginning with `FIX` that states what was wrong and what the line does now. |
| `REPORT.docx` | The audit report, one or two pages. One bullet per change: the file and lines, the reason, the change, and its effect on the results. Decisions that belong to the author are listed separately and are not made for you. |
| `METHOD_FIT.docx` | The method-fit assessment, one page: a score from 0 to 10 for how well the statistical method suits the structure of the data and the research question. When the method is clearly unsuitable (5 or less), it also lists the violated model assumptions and the recommended alternative methods. It judges the choice of method, not the code, and is advisory. Without data or a paper it states that the fit could not be assessed. |
| `CERTIFICATE.md` | The record of the review: who checked what, the verdicts, what was executed, what could not be verified, and what was set aside as immaterial. |
| `CHANGES.diff` | The line-by-line difference between the submitted and the corrected code. |
| `original/`, `review/` | A read-only copy of the submitted code, and the working record (findings, check scripts, logs). |
| `work/`, `INTAKE.md`, `SPEC.md` | Working files of the run. They can be ignored. |

The submitted files are never edited. All work is done on copies.

## How it works

A shell script coordinates the run. Model sessions never talk to each other; they exchange files, and scripts decide what passes.

1. **Prepare (no model).** The code is run twice to establish whether it runs and whether its results are reproducible. The input data are profiled for repeated identifiers, missing-value codes and merge keys. The statistical methods in the code are recognised and matched to *principle cards*: five to ten rules per method, each quoted from a textbook with its page.
2. **Audit (two model sessions).** Two reviewers read the code independently, in private folders and in opposite directions: one forward along the data flow, one backward from each reported number. The second also checks every method against its card. Each finding must come with evidence and with a script that demonstrates the defect.
3. **Fix and verify.** One session corrects each demonstrated defect with the smallest possible change, or rebuts the finding in writing. Scripts then run the corrected code, compare every output with the original, and rerun the reviewers' check scripts. New reviewer sessions judge the corrected code before they see the fixer's explanations.
4. **Finish (no model).** The corrected code, the report, the certificate and the diff are written. If the reviewers found nothing, the original code is certified unchanged.

### What counts as an error

A finding blocks certification only if it is *material*, that is, if at least one of the following holds:

- the **sign** of a reported estimate changes;
- a **conclusion** changes: a test crosses its significance level, an interval changes whether it covers the null value, or a different model, variable or group is selected;
- a reported estimate or its standard error moves by **10% or more, or by one standard error or more**;
- a reported number **is not what its label says** (another estimand, sample, unit or scale);
- the code **does not run or is not reproducible**.

A defect that changes an output without meeting any criterion is corrected once and never causes another round. Anything that changes no output (style, naming, layout, an equally valid function) is not reported. The criteria follow the conventions of reproducibility research; their basis and limits are given in [`docs/DESIGN.md`](skills/cerberus-in-silico/docs/DESIGN.md).

## Full and lite modes

| | **Full** (default) | **Lite** |
|---|---|---|
| Audit | two independent reviewers; methods checked against the principle cards | the same |
| Method without a card | one further session reads the relevant textbook sections, writes the card and checks the code against it | the method is listed on the certificate as *not verified* |
| Certification | two new reviewers, both must pass; the first round re-reads all of the code | one new reviewer, of a different model from the fixer; reviews the changes |
| Method fit | one session judges whether the method suits the data and the research question; advisory | the same |
| Rounds of fix and certify | up to 3 | up to 2 |
| Model sessions in a one-round run | 6, or 7 when a method has no card | 5 |
| Intended for | results to be published or acted on; uncommon methods | routine checks, drafts, many scripts |

**Coverage.** The two modes run the same audit, so they are expected to find the same errors in the submitted code, apart from methods without a card. Lite gives up the second, independent verification of the corrections, and it does not review methods outside the card library.

**Time.** A full run on the Python self-test (about 60 lines of code, five planted errors) took 19 to 25 minutes; on the sound version of the same study, where nothing needed correction, it took 6 minutes. Longer code, a second round of correction, or a method without a card add to this. Lite runs fewer and shorter sessions; its saving has not been measured.

**Subscription.** Cerberus runs on the subscriptions of the agents and never on an API key: every session uses the subscription login of its agent, and an API key present on the computer is not used, so a run is not billed per token. The minimum is a paid plan that includes the command-line agent: Claude Pro for Claude Code and, if Codex is used as the second family, ChatGPT Plus. These entry plans have not been tested; their usage limits are lower, and a run interrupted by a limit resumes from where it stopped once the limit resets. For regular use, or for projects with many scripts, Claude Max and ChatGPT Pro are recommended: the runs reported here used these two plans.

**Choosing a mode.** Full is used unless you ask otherwise.

- One run in lite mode: say *"run cerberus lite on …"*.
- Lite as your default: say *"make lite my default cerberus mode"*. To return: *"make full my default"*.
- A lite run that ends *not certified*, or that lists methods as *not verified*, should be repeated in full mode.

## The reference library

Reviewers are given the rule and its source rather than asked to recall it.

- **Principle cards.** 72 cards cover common methods (regression and its standard errors, panel models, difference-in-differences, instrumental variables, matching, multiple testing, cross-validation, bootstrap, multilevel and Bayesian models, network and text methods) and two language topics (missing values; merges and joins). Every rule on a card is a verbatim quotation with a page reference, and a script verifies each quotation against the page.
- **Works shipped with the repository.** The section files of 20 openly licensed works are included: causal-inference and econometrics texts, *Journal of Statistical Software* papers, the R manuals, and the pandas, scikit-learn, NumPy, statsmodels, Python and dplyr documentation. Sources and licences are listed in [`reference_books/md/NOTICE.md`](reference_books/md/NOTICE.md).
- **Further books.** Setup offers the standard textbooks of your field. Those offered free of charge by their authors or publishers are downloaded from the official page to your own computer, for your own use; they are not redistributed here.
- **Language manuals.** Setup also offers the official manuals of the languages you write. The Stata and SAS manuals are downloaded from the vendors' sites to your computer. IBM does not permit automated download of the SPSS manuals; setup gives the link to open in a browser and the place to save each file.
- **Your own documents.** To add a textbook chapter, a method paper, a package manual or your lab's guidelines, put the files (PDF, Markdown or text) in `~/.claude/reference_books/inbox/` and say *"add my documents to cerberus"*. They are divided into sections on your computer and stay there. A principle card you wrote yourself goes in `~/.claude/reference_books/cards/`.

## Evidence base

The design follows 20 conclusions drawn from 144 papers on LLM code review, LLMs as judges, human code review, multi-agent systems and errors in research code, each read in full. A conclusion was kept only where at least two independent studies report a measured result; the evidence against each is recorded beside it. See [`docs/CONSENSUS.md`](skills/cerberus-in-silico/docs/CONSENSUS.md) for the conclusions, [`docs/DESIGN.md`](skills/cerberus-in-silico/docs/DESIGN.md) for the reasoning, and [`design_literature/`](design_literature/) for the list of papers and our notes on each.

## Requirements

- Claude Code, logged in with a subscription account (`claude auth login`). A second agent family (Codex or Gemini CLI) is recommended, because reviewers from two families share fewer blind spots than two models of one family. It is not required: with Claude Code alone, two different Claude models fill the reviewer seats, and the certificate records this.
- Python 3.9 or later. Setup builds a private environment for the skill's own scripts and does not alter your Python installation.
- R or Stata only if the code under review is written in them. Without the language installed, the code is still reviewed, by reading.
- macOS or Linux. Windows is supported experimentally, through Git Bash (installed with Git for Windows; WSL is not needed): the scripts were adapted for Windows but have so far been run only on macOS. On Windows, setup runs a one-minute check of the installation that uses no AI. If it fails, please report what it prints; the fallback is to install Claude Code and Cerberus inside WSL (Linux inside Windows), where they run as on Linux.

## Command-line reference

Everything above can also be run directly. `SK=~/.claude/skills/cerberus-in-silico`.

```bash
bash $SK/scripts/setup.sh                      # setup status and the questions still open
bash $SK/scripts/setup.sh guide                # what to provide and what is returned
bash $SK/scripts/setup.sh add FILE [ID]        # add a reference document of your own
bash $SK/scripts/setup.sh mode lite            # set the default mode (full | lite)

bash $SK/scripts/certify.sh FOLDER             # run; options: -m full|lite  -d DATA_DIR  -s PAPER  -o OUT_DIR  -r MAX_ROUNDS
bash $SK/scripts/selftest.sh python            # seeded example with planted defects (also: r, stata)
bash $SK/scripts/selftest.sh clean             # sound code: counts false alarms
bash $SK/scripts/selftest.sh check             # one minute, no AI used: does the pipeline run on this computer?
```

An interrupted run resumes when the same command is run again. Details: [`SKILL.md`](skills/cerberus-in-silico/SKILL.md) and [`docs/TECHNICAL_NOTES.md`](skills/cerberus-in-silico/docs/TECHNICAL_NOTES.md).

## Repository layout

```
skills/cerberus-in-silico/   the skill
  SKILL.md                   instructions for the agent that runs the skill
  scripts/                   setup, the driver (certify.sh), the checking scripts, the library tool
  prompts/                   instructions for the auditor, fixer and certifier sessions
  docs/                      design, evidence, library, technical notes, the overview figure
  selftest/                  one study in Python, R and Stata with planted defects, and a sound version; a stand-in agent for the check
reference_books/             the reference library, copied to ~/.claude/reference_books by install.sh
  cards/                     72 principle cards
  md/                        section files of the 20 shipped works; NOTICE.md lists sources and licences
  index/, INDEX.md           tables of contents of the section files
  METHOD_ROUTES.md           method -> the sections that govern it
design_literature/           the 144 papers behind the design: list, per-paper notes, claims table
assets/                      logo
install.sh
```

## Limitations

- A certificate records what was checked and by whom. It is not a proof that no error remains.
- Every run reported here was made on macOS. Linux is supported by design and Windows through Git Bash; neither has been run by the authors with real models.
- Reviewers are language models. Nothing forces a reviewer to have read every line, and two reviewers can share a blind spot even when they come from different vendors. The scripted checks (output comparison, rerun of check scripts, quotation verification) cover only what a script can observe.
- The materiality criteria are conventions and have not been validated on this pipeline. A defect below them is listed for the author, not declared harmless.
- With real models the pipeline has been run end to end four times (7 December 2026, full mode): three times on the Python self-test with five planted defects, and once on the sound version of the same study. With the default seats (Codex leads, Claude second) both auditors reported all five defects, all five were corrected, and both certifiers passed the result in one round. A repeat of that run corrected four: both auditors examined the fifth (uncorrected multiple testing), found that the correction changed no printed result, and reported no finding, so it remained in the certified code. With the seats reversed all five were reported, four were corrected, and the fifth (uncorrected multiple testing) was recorded on the certificate as a note and left in the code. On the sound version of the same study (no planted defect) both auditors passed the code with no finding, and it was certified unchanged. Three runs on one study are not a measurement of detection or false-alarm rates: run the self-test on your machine, with your models, before you rely on a certificate.
- The script that matches the methods in the code to reference cards covers Python, R and Stata. For SPSS and SAS the reviewer selects the cards itself.
- Support for Gemini CLI follows its documented command line and has not been run by the authors.

## Update notes

New entries are added at the top.

- **10 December 2026.**
  - **Method-fit assessment.** Each run now also produces `METHOD_FIT.docx`, a one-page judgement of how well the statistical method suits the structure of the data and the research question. One further model session, running alongside the audit, compares the distribution of the data (for example, the share of zeros and the variance relative to the mean of a count outcome), the assumptions stated on the method's principle card and the research question in the paper, and gives a score from 0 to 10. When the method is suitable, the document gives the score and one paragraph. When it is clearly unsuitable (a score of 5 or less), the document also lists the violated model assumptions and the recommended alternative methods and models, such as a negative binomial model for an overdispersed count outcome with many zeros. The assessment concerns the choice of method only: errors in the implementation are corrected by the audit, as before, and do not affect the score. The input data and the paper are each a basis for the assessment; when only code is submitted, without either, the document states that the method fit could not be assessed and gives no score. The assessment is advisory: it changes no code and does not affect certification. It adds one model session to each run and can be switched off with `CERT_SKIP_FIT=1`. The overview figure shows the new step.
  - **Plain Word reports.** `REPORT.docx` and `METHOD_FIT.docx` are now set in Times New Roman, 12 pt, black, with 1.5 line spacing and no other formatting.

## Licence

Copyright © 2026 Likun Cao. The original material in this repository (the skill, its scripts and prompts, the documentation, the principle cards, the self-test examples and the notes under `design_literature/`) is licensed under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/); the full text is in [`LICENSE`](LICENSE). You may install it, run it on your own work, and share unmodified copies with attribution, for non-commercial purposes. You may adapt it for your own use; adapted versions may not be distributed. The licence does not cover third-party material, which is described in the next section.

## Third-party material and removal

The principle cards quote textbooks briefly, with full attribution. The works under `reference_books/md/` are distributed under their own open licences ([`NOTICE.md`](reference_books/md/NOTICE.md)). `design_literature/` contains our notes on published papers and links to them, not the papers. No ownership of third-party work is claimed.

If you hold rights in any material in this repository and object to its inclusion, open an issue identifying the work. It will be removed promptly, and no justification is required.
