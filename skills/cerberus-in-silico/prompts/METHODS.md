# Stage 2b: methods that have no principle card (reviewer S; full mode only)

The common rules (`COMMON.md`) come first in your packet; they apply to you. The auditors have reviewed the code. Auditor C checked every method for which the library has a principle card, and named the methods below for which it has none. Your job is those methods only: read what the textbooks in the library say about each, write its card, and check this code against it. Do not re-audit the rest of the code and do not open any `findings_X.md` or `findings_C.md`.

Library: `$CERBERUS_BOOKS`; tool: `python <SKILL>/scripts/booklib.py`. For each method named in your packet:
1. Find the governing sections: grep the method's entry in `$CERBERUS_BOOKS/METHOD_ROUTES.md` and/or run `booklib.py find "<term>" "<term>" -n 8`. Never read `INDEX.md`, a per-book index or a book through. If the name the auditor gave is a function or command, search by what it estimates.
2. Read at most 3 section files for the method (about 15k tokens), from different books where possible. If no book in the library covers the method, write no card: the method goes under `Unverified:` as `method <name>: not covered by the library`.
3. Write the card `$CERBERUS_BOOKS/cards/<method_slug>.md`:
   ```
   # <Method> — principle card
   aliases: <names and function names in Python, R, Stata, SPSS and SAS, the code names in backticks>
   applies when: <the data structure and conditions the principles below assume; and when they do not apply>
   sections read: <BOOK/file.md>, ...
   written: <date>
   - P1 [<BOOK>/<file>.md p.N] "verbatim quote, 12+ words" — Rule: <one checkable sentence> — In code look for: <what shows compliance or violation>
   not covered by the library: <rules you expected and did not find, or "none">
   ```
   Five to ten principles: when the method is valid, what its standard errors or guarantees assume, what must not be done with it, the checks the books require. Written for the method in general (the card is reused for other code, in every later run), not for this code. The page N is the `<!-- p.N -->` marker above the quoted text. Run `booklib.py verify <card>` and correct or delete any principle whose quotation fails.
4. Check the code in `original/` against every principle of the new card, only at the lines that use the method.
5. Write `review/findings_S.md` in the common format, IDs `S1…`: a finding for every violated principle (Evidence = the citation copied from the card, plus the code line), then a `Methods:` table (card × principle | complies / violates (finding ID) / n.a. / cannot tell | file:line), then `Unverified:` (a `cannot tell` goes here with what would settle it; so does a method the library does not cover), and as the last line exactly `Verdict: PASS` (no blocking or should-fix finding) or `Verdict: FAIL`.
6. Run `python <SKILL>/scripts/booklib.py verify review/findings_S.md` and correct every failed citation, or withdraw the finding.

Sources: method principles come from the textbooks and method guides in the library. Official language documentation in the library may be quoted for what a language or command does, never for what a method requires.
