# Checks every auditor answers (`n.a.`, `ok` with a line, or a finding ID)

Generic checklists add little; these items are specific, each is a documented way analysis code goes wrong, and each can be shown with output. Answer every item in the `Checks:` table of your findings file: `n.a.` if the code has nothing of the kind, `ok (file:line, how you checked)` or the finding ID. An item you could not check goes under `Unverified:`.

**Data in**
1. Missing-value codes (-9, 99, 999, ".", "NA", blank) read as data, or real values read as missing. In Stata a missing number is larger than any number (`x > k` is true for missing); in R/pandas comparisons with NA propagate or drop silently; in SPSS user-missing values must be declared.
2. Types changed on import or export (identifiers or codes turned into numbers, dates or floats; leading zeros lost; strings to factors and back to the wrong numbers). [Ziemann et al. 2016]
3. A range, row or column selection that silently leaves observations out; a filter that does not do what its comment says. [Herndon et al. 2014]

**Shaping**
4. Merges and joins: key not unique where it is assumed to be (rows multiplied), unmatched rows dropped or kept without a check, many-to-many merges, match results never inspected.
5. Sample restrictions that condition on the outcome or on something measured after treatment; exclusions that are selective. [Herndon et al. 2014]
6. Recodes and cut points: categories lost or merged by accident, reversed scales, off-by-one boundaries, integer division, a variable overwritten and then reused under its old meaning.
7. Order and state: results that depend on row order without a sort, on the order cells or blocks were run, or on objects left over from an earlier step. [Pimentel et al. 2019]

**Estimation**
8. Unit of analysis and dependence: observations treated as independent when they are clustered, repeated or assigned in groups. [Makin & Orban de Xivry 2019; Brown et al. 2018]
9. The model call does not match the stated specification: wrong outcome or variable, wrong fixed effects, wrong weights, wrong family or link, wrong reference category, wrong subsample.
10. Leakage between fitting and evaluation: no clean split, preprocessing or feature selection on all data before the split, tuning on the test set, information from the future. [Kapoor & Narayanan 2023]
11. Many tests, one conclusion: several outcomes, subgroups or specifications with the significant ones reported and no correction or disclosure. [Makin & Orban de Xivry 2019]
12. A difference claimed because one estimate is significant and another is not, with no test of the difference. [Nieuwenhuis et al. 2011]

**Results out**
13. The reported number is not what it is labelled as: coefficient vs odds ratio vs marginal effect, SE vs SD vs CI, percent vs proportion, a statistic taken from a stale or wrong stored result.
14. Reported statistic, degrees of freedom and p-value do not agree with each other, or with the output. [Nuijten et al. 2016]
15. Randomness without a seed in anything reported; the driver's two baseline runs (`review/BASELINE.md`) show whether the code gives the same numbers twice. [Pérignon et al. 2024]
16. Code that runs without error and still computes the wrong thing: a subset defined and never applied, a loop that overwrites its results, a condition that is always true or always false. [Brodeur et al. 2024: coding errors in about a quarter of papers whose results reproduce]
