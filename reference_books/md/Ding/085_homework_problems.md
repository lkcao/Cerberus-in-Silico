# III Observational studies > The Doubly Robust or the Augmented Inverse Propensity Score Weighting Estimator for the Average Causal Effect > Homework problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 204-207. Cite as [Ding/085_homework_problems.md p.N].

<!-- p.204 -->
178
12 Doubly Robust Estimator
12.5
Homework problems
12.1
A sanity check
Consider the case in which the covariate is discrete X ∈{1, . . . , K} and the
parameter of interest is τ. Without imposing any model assumptions, the
estimated propensity score ˆe(X) equals ˆe[k] = ˆpr(Z = 1 | X = k), the pro-
portion of units receiving the treatment, and the estimated outcome means
are the sample means of the outcomes ˆ¯Y[k](1) = ˆE(Y | Z = 1, X = k)
and ˆ¯Y[k](0) =
ˆE(Y
| Z = 0, X = k) under treatment, within stratum
X = k (k = 1, . . . , K). Show that the stratified estimator, outcome regression
estimator, HT estimator, Hajek estimator, and doubly robust estimator are
all identical numerically.
12.2
An alternative form of the doubly robust estimator for τ
Motivated by (12.7), we have an alternative form of the doubly robust esti-
mator for µ1 = E{Y (1)}:
˜µdr2
1
=
E
h
Z{Y −µ1(X,β1)}
e(X,α)
i
E
h
Z
e(X,α)
i
+ E{µ1(X, β1)}.
Show that ˜µdr2
1
= µ1 if either e(X, α) = e(X) or µ1(X, β1) = µ1(X). Give the
analogous formula for estimating µ0. Give the sample analog of the doubly
robust estimator for τ based on these formulas.
Remark: This form of doubly robust estimator appeared in Robins et al.
(2007).
12.3
An upper bound of the bias of the doubly robust estimator
Consider the population version of the doubly robust estimator ˜µdr
1
for
E{Y (1)}. Show that
|˜µdr
1 −E{Y (1)}| ≤
s
E
{e(X) −e(X, α)}2
e(X, α)2

× E
h
{µ1(X) −µ1(X, β1)}2i
.
Find the analogous upper bound for the bias of ˜µdr
0 for E{Y (0)}.
Remark: You may find Section A.1.4 useful for the proof.
12.4
Data analysis of Example 10.1
Analyze the dataset cps1re74.csv using the methods discussed so far.

<!-- p.205 -->
12.5 Homework problems
179
12.5
Analyzing a dataset from the Karolinska Institute
Rubin (2008) used the dataset karolinska.txt to illustrate the ideas of causal
inference in observational studies. The dataset has 158 cardia cancer patients
diagnosed between 1988 and 1995 in Central and Northern Sweden, 79 diag-
nosed at large volume hospitals, defined as treating more than ten patients
with cardia cancer during that period, and 79 diagnosed at the remaining
small volume hospitals. The treatment z is the indicator of whether a patient
was diagnosed at a large volume hospital. The outcome y is whether the pa-
tient survived longer than 1 year after the diagnosis. The covariates x contain
information about age, whether a patient was from a rural area, and whether
a patient was male.
karolinska = read.table("karolinska.txt", header = TRUE)
z = karolinska$hvdiag
y = 1 - (karolinska$year.survival == 1)
x = as.matrix(karolinska[, c(3, 4, 5)])
Analyze the dataset using the methods discussed so far.
12.6
Recommended reading
Lunceford and Davidian (2004) gave a review and comparison of many meth-
ods discussed in Chapters 11 and 12.

<!-- p.206 -->

<!-- p.207 -->
13
The Average Causal Effect on the Treated
Units and Other Estimands
Chapters 10–12 focused on the identification and estimation of the average
causal effect τ = E{Y (1) −Y (0)} under the ignorability and overlap as-
sumptions. Conceptually, it is straightforward to extend the discussion to the
average causal effects on the treated and control units:
τT
=
E{Y (1) −Y (0) | Z = 1},
τC
=
E{Y (1) −Y (0) | Z = 0}.
If τT and τC differ from τ, then the average causal effects are heterogeneous
across the treatment and control groups. Whether we should estimate τT, τC
or τ depends on the practical question of interest.
Because of the symmetry, this chapter focuses on τT. Chapter 13.4 also
discusses extensions to other estimands.
13.1
Nonparametric identification of τT
The average causal effect on the treated units equals
τT = E(Y | Z = 1) −E{Y (0) | Z = 1},
where the first term E(Y | Z = 1) is directly identifiable from the data and
the second term E{Y (0) | Z = 1} is counterfactual. The key assumption to
identify the second term is the following ignorability and overlap assumptions.
Assumption 13.1 Z
Y (0) | X and e(X) < 1.
Because the key is to identify E{Y (0) | Z = 1}, we only need the “one-
sided” ignorability and overlap assumptions. Under Assumption 13.1, we have
the following identification result for τT.
Theorem 13.1 Under Assumption 13.1, we have
E{Y (0) | Z = 1}
=
E {E(Y | Z = 0, X) | Z = 1}
=
Z
E(Y | Z = 0, X = x)f(x | Z = 1)dx.
181
