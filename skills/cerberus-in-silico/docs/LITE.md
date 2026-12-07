# Lite mode: what it omits from full mode

Lite is a mode of this skill, not a separate one: `certify.sh -m lite` for one run, `setup.sh mode lite` as the default, `setup.sh mode full` to switch back. A run folder remembers the mode it started in (`review/MODE.txt`) and resumes in it.

The two modes share stages 0 to 3, except stage 2b: the script-made baseline, data profile and method brief, two independent auditors (C holding the principle cards), the materiality threshold, the rerun of the reviewers' checks, and one fixer.

## What lite leaves out
1. **Reading the books for a method that has no card** (stage 2b). In full mode, when auditor C names a method the library has no card for, one session reads up to three textbook sections, writes the card and checks the code against it. Lite lists the method on the certificate under "Not verified". Lost: the method check for uncommon methods, and the new card. Cost avoided: one session, only in runs where such a method occurs.
2. **The second certifier, and the full re-read in round 1.** Full mode runs two certifiers each round and both read all of `work/` once more in round 1. Lite runs one certifier, from the seat whose model differs from the fixer's, on the diff, every changed line and what it feeds. Lost: a second opinion on the fixes, and a second chance to catch what both auditors missed. Cost avoided: one session per round, and a shorter certifier session.
3. **The round limit is 2 instead of 3.** `-r 3` restores 3.

## Expected effect
Sessions in a one-round run with no method lacking a card: full 5 (X, C, fixer, two certifiers), lite 4 (X, C, fixer, one certifier). The saving in tokens has not been measured. `scripts/selftest.sh python -m lite` and `-m full` measure both on your machine.

## When to use full mode instead
Code for a submission or a published result; methods outside the card library (the certificate's "Not verified" lists them); a lite run that ended NOT CERTIFIED.
