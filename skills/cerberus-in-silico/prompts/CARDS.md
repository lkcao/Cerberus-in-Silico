# Writing principle cards for the reference library

You are preparing reference cards that a method reviewer will later use to check analysis code. A card states what standard textbooks say must hold for a method to be used correctly. It is written once and reused for every later review, so it must be accurate, general (about the method, not about any particular code) and verifiable.

Library: `$CERBERUS_BOOKS`. Section files are under `$CERBERUS_BOOKS/md/`. Tool: `python <SKILL>/scripts/booklib.py`.

For each method assigned to you below:
1. If one of the existing cards listed below already covers it, skip it and say so.
2. Read the section files listed for it (at most 3; prefer different books; if a listed section turns out to be about something else, run `python <SKILL>/scripts/booklib.py find "<term>" "<term>" -n 8` once and pick better ones). Read several files in the same turn.
3. Write `$CERBERUS_BOOKS/cards/<method_slug>.md`:
   ```
   # <Method> — principle card
   aliases: <names and function names in Python, R, Stata, SPSS and SAS by which this method appears in code>
   applies when: <the data structure and conditions the principles below assume; and when they do not apply>
   sections read: <BOOK/file.md>, ...
   written: <date>
   - P1 [<BOOK>/<file>.md p.N] "verbatim quotation, 12 words or more" — Rule: <one checkable sentence> — In code look for: <what shows compliance or violation>
   - P2 ...
   not covered by the library: <rules a reviewer would need that these sections do not state, or "none">
   ```
   Five to ten principles: the conditions under which the method is valid; what its standard errors or guarantees assume; what must not be done with it; the checks the books require. Rules that matter for whether a reported number is right, not derivations or history. The page N is the `<!-- p.N -->` marker above the quoted text. Copy quotations exactly; do not join text across a formula.
4. If the sections do not support at least three principles, write the card with what they do support and say plainly under `not covered` what is missing. Do not pad a card with rules you know but cannot quote.

When all your cards are written, run once: `python <SKILL>/scripts/booklib.py verify <card> <card> ...` and correct or delete every principle whose quotation fails, until it reports PASS. Then reply with one line per method: card written / skipped (covered by <card>) / thin (<what is missing>).

Work autonomously. Write only under `$CERBERUS_BOOKS/cards/`.

Sources: method principles come from the textbooks and method guides in the library. Official language documentation in the library (pandas, scikit-learn, Python, R manuals, dplyr, and the Stata, SPSS and SAS manuals) may be quoted for what the language does (missing values, merges, defaults of a command), never for what a method requires.
