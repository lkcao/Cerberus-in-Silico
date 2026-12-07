# The reference library: how the textbooks are used

The method reviewer (auditor C, and seat S for a method that has no card yet) does not judge statistical methods from memory. It checks the code against what standard textbooks say, and every method finding carries a verbatim sentence and a page number taken from a card whose quotations a script has verified. This file explains how the books are prepared so that this costs a few thousand tokens instead of a few hundred thousand, which books are in the library, and on what terms each was obtained.

## 1. The problem the library solves

A model asked "is this use of clustered standard errors appropriate?" will answer fluently whether or not it knows. Published evaluations of language models on choosing and judging statistical methods report low accuracy, and a judge is unreliable on questions it could not answer itself; a reference fixes much of that (see `DESIGN.md`, section 4, and `CONSENSUS.md`). So the reviewer is given the reference. The difficulty is size: a single textbook is several hundred thousand tokens, and reading a whole book to check one regression is not feasible.

## 2. Three layers, each cheaper than the one below

```
 cards/<method>.md          ~500 tokens     5-10 cited principles for one method      read every time
        ▲ written once, from
 md/<BOOK>/<nnn>_<section>.md   2-5k tokens  one section of one book, page-marked      read once per method
        ▲ located through
 METHOD_ROUTES.md / booklib.py find         63 methods -> their sections; search       costs no tokens
        ▲ built from
 pdf/<book>.pdf                                the books                                never read directly
```

**Section files.** `booklib.py build` cuts every PDF into one markdown file per section, following the PDF's bookmarks (or, for books without bookmarks, numbered headings or running heads in the text). No file is longer than about fourteen pages; the median is 2–5 thousand tokens. Every page begins with a marker `<!-- p.N -->`, where N is the page of the PDF, so that a quotation can be cited to a page and checked.

**Routes.** `METHOD_ROUTES.md` maps 63 methods (ordinary least squares, clustered errors, multiple testing, cross-validation and leakage, instrumental variables, centrality, and so on) to the section files most likely to state the governing rules, ranked, at most two per book. For anything not listed, `booklib.py find "<term>" "<term>"` ranks sections by title first and text second. Both are plain scripts.

**Principle cards.** Most cards are shipped. For a method with no card, seat S (full mode) reads at most three section files and writes one: five to ten principles, each a verbatim quotation with its page, a one-sentence rule, and what to look for in code; plus an `applies when` line stating the data structure and conditions the rules assume. From then on, in any project, the method reviewer reads the card. A card is a summary, not the book: where the code falls outside what the card covers, auditor C records `cannot tell` and does not stretch a rule.

**Verification.** `booklib.py verify <file>` takes every citation of the form `[<BOOK>/<file>.md p.N] "quotation"` and checks that the quotation is on that page (or the page before or after, to allow for a sentence that crosses a page break), after normalising spacing, hyphenation and ligatures. Shipped cards were verified when they were built. In a run the driver verifies the findings of seat S (stage 2b); a failed citation sends S back once, to correct it or to mark the finding void. Auditor C copies its citations from the cards; no script re-checks the copy. This catches invented quotations. It does not check that the principle applies to the code: that judgment stays with the reviewer and the certifiers.

## 3. How the cards reach a review

1. `cert.py cardmatch` (no tokens) recognises the methods the code calls and puts their cards into `METHOD_BRIEF.md`, with the names of all other cards.
2. Auditor C checks the code against each principle, stating what makes the principle apply here and what the code does about it: complies, violates, not applicable, cannot tell. It opens any other card whose method it sees in the code, including methods written by hand.
3. A method with no card at all: in full mode one session (seat S, `prompts/METHODS.md`) finds up to three sections by routes or search, writes and verifies the card, and checks the code against it; in lite mode the method is listed as not verified.

A violation the books do not cover can still be reported, but then it needs executed evidence like any other finding. A method choice that is defensible but not what the books prefer is a note, not a finding.

`scripts/build_cards.sh` writes cards ahead of time for every method in `METHOD_ROUTES.md` (sessions of four methods each, at most three sections per method, quotations verified at the end). The library ships with 72 cards; `booklib.py verify` finds every quotation in them on the cited page. A card can still be thin where the books are thin: each card says so under `not covered by the library`.

## 4. Layout and commands

`$CERBERUS_BOOKS` (default `~/.claude/reference_books`):

| Path | What |
|---|---|
| `pdf/` | the books |
| `md/<BOOK>/<nnn>_<slug>.md` | section files, about 1,100 for the 20 shipped works |
| `index/<BOOK>.md` | one line per section file: pages, approximate tokens, title, sub-headings |
| `INDEX.md` | all books with their chapters |
| `METHOD_ROUTES.md` | method → section files |
| `cards/` | principle cards (72 shipped) |
| `LIBRARY_GAPS.md` | topics the shipped works do not cover |

```bash
B=~/.claude/skills/cerberus-in-silico/scripts/booklib.py
python $B find "instrumental variables" "two-stage least squares" -n 6   # which sections cover a method
python $B verify some_findings.md                                         # are the quotations on the cited pages
python $B cards                                                           # existing cards
python $B build ETM                                                       # (re)build one book; no argument = all
python $B routes                                                          # rebuild METHOD_ROUTES.md
bash ~/.claude/skills/cerberus-in-silico/scripts/build_cards.sh           # write cards for routed methods that have none
```

**Adding a document of your own.** `booklib.py add <file.pdf|.md|.txt> [ID] ["citation"]` copies the file into the library, splits it into section files and indexes it; only that document is built. PDF needs PyMuPDF. If a rebuild changes section file names, re-verify the cards (`booklib.py verify $CERBERUS_BOOKS/cards/*.md`).

**Choosing books.** Only widely recognised standard texts: a reviewer's citation is only as good as the authority of what it cites. Known thin spots in the shipped works: cluster-robust inference with few clusters and the choice of clustering level, and modern difference-in-differences. The catalog titles ClusterGuide and DiDGuide (fetched, not shipped) cover both.

## 5. The books, and the terms on which each was obtained

**What is distributed.** The repository ships the section files of the 20 catalog entries whose licence allows adapted copies to be redistributed (CC BY, CC BY-SA, CC BY-NC-SA, BSD, MIT, PSF, the R manuals' permission notice); `reference_books/md/NOTICE.md` lists them with source, licence and the changes made. Entries under a no-derivatives licence, free copies with rights reserved, and subscription titles are not distributed: each user fetches them from the official page. A user's own documents (`booklib.py add`) stay on the user's machine.

**The catalog.** `scripts/catalog.json` lists 64 titles (textbooks, method guides, Journal of Statistical Software papers, official language documentation) with the page each is offered at, the terms stated there, a tier (`open` = open licence stated on the page; `free` = free official copy, rights reserved; `subscription`) and the fields it serves. `booklib.py catalog <field|all>` shows it; `booklib.py fetch <ID ...>` downloads from the official page to the user's machine and splits; `setup.sh` offers three starter books by field and the documentation of the user's languages (Python, R, Stata, SPSS, SAS; the Stata, SPSS and SAS manuals are vendor documentation, fetched to the user's machine and not redistributed; the SPSS manuals must be saved by hand from IBM's page, because IBM does not permit automated download). HTML documentation is fetched page by page and cut at its headings; a "page" in a citation to it is a heading-delimited part of the file. Official documentation is an accepted source for the language-semantics cards (`language_semantics_*.md`), which state what a language does (how missing values compare, sort and sum; what a merge does to row counts), not what a method requires.

**Terms of the titles that are not shipped.** `booklib.py catalog all` prints, for every title, the page it is offered at, the terms stated there and its tier. *Open* titles under a no-derivatives licence and *free* titles (rights reserved) are downloaded from the official page for the user's own use and must not be redistributed. *Subscription* titles require the user's own access. Principle cards quote one or two sentences per principle with full attribution and can be shared. This note describes what the sources state; it is not legal advice.
