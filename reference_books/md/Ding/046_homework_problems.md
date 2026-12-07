# II Randomized experiments > Rerandomization and Regression Adjustment > Homework Problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 122-125. Cite as [Ding/046_homework_problems.md p.N].

<!-- p.122 -->
96
6 Rerandomization and Regression Adjustment
6.6
Homework Problems
6.1
FRT under ReM
Describe the FRT under ReM.
6.2
Invariance of the Mahalanobis Distance
Prove Lemma 6.1.
6.3
Bias of the difference-in-means estimator under rerandomization
Assume that we draw Z = (Z1, . . . , Zn) from a CRE and accept it if and only
if ϕ(Z, X) = 1, where ϕ is a predetermined balance criterion. Show that if
n1 = n0 and
ϕ(Z, X) = ϕ(1n −Z, X),
(6.14)
then ˆτ is unbiased for τ. Verify that rerandomization using the Mahalanobis
distance satisfies (6.14) if n1 = n0. Give a counterexample that ˆτ is biased for
τ when these two conditions do not hold.
Remark: ϕ(Z, X) can be a general balance criterion in this problem. ReM
is a special case with ϕ(Z, X) = I(M ≤a).
6.4
Equivalent form of R2 in the CRE
Prove Proposition 6.1.
6.5
More on linear projections of the potential outcomes onto covariates
Show that
S2(1 | X) = SY (1)X(S2
X)−1SXY (1)
where SXY (1) is the finite population covariance between Yi(1)’s and Xi’s,
SY (1)X = ST
XY (1), and S2
X is the finite population covariance matrix of Xi’s.
Find the analogous formulas for S2(0 | X) and S2(τ | X).
6.6
Comparing the true variances within the family of linearly adjusted esti-
mator
Show that the variance ˆτ(β1, β0) decomposes into
var{ˆτ(β1, β0)} = var{ˆτ(˜β1, ˜β0)} + var{ˆτ(β1, β0) −ˆτ(˜β1, ˜β0)}
where ˜β1 and ˜β0 are the coefficients of Xi in the OLS projection of Yi(1)’s
and Yi(0)’s onto (1, Xi)’s, respectively.
Remark: Li and Ding (2017, Example 9) derived the decomposition. It
shows that based on the true variance, ˆτ(˜β1, ˜β0) is an optimal choice within

<!-- p.123 -->
6.6 Homework Problems
97
the family of linearly adjusted estimator because var{ˆτ(β1, β0) −ˆτ(˜β1, ˜β0)} is
always non-negative.
6.7
Lin’s estimator for covariate adjustment
Prove Proposition 6.2.
6.8
Predictive and projective estimators
Prove (6.8) and (6.10).
6.9
Equivalent form of the covariate-adjusted estimator
Prove (6.11) and (6.12).
6.10
ANCOVA also adjusts for covariate imbalance
This problem gives a result for ANCOVA that is similar to (6.12).
Show that
ˆτF = ˆτ −ˆγT
FˆτX,
where ˆγF is the coefficient of Xi in the OLS fit of Yi on (1, Zi, Xi).
6.11
Regression adjustment / post-stratification of CRE
Prove Proposition 6.3.
Remark: Sometimes ˆτps or ˆτL may not be well-defined. In those cases, we
treat ˆτps and ˆτL as equal. You can ignore this complexity in the proof.
6.12
More on the difference-in-difference estimator in the CRE
This problem gives more details for the difference-in-difference estimator in
the CRE in Section 6.2.3.3.
Show that ˆτ(1, 1) is unbiased for τ, calculate its variance, and show that
ˆV (1, 1) is a conservative estimator for the true variance of ˆτ(1, 1). When does
E{ ˆV (1, 1)} = var{ˆτ(1, 1)} hold?
Compare the variances of ˆτ(0, 0) and ˆτ(1, 1) to show that
var{ˆτ(0, 0)} ≥var{ˆτ(1, 1)}
if and only if
2n0
n β1 + 2n1
n β0 ≥1,
where
β1 =
Pn
i=1(Xi −¯X){Yi(1) −¯Y (1)}
Pn
i=1(Xi −¯X)2
,
β0 =
Pn
i=1(Xi −¯X){Yi(0) −¯Y (0)}
Pn
i=1(Xi −¯X)2
are the coefficients of Xi in the OLS fits of Yi(1) and Yi(0) on (1, Xi), respec-
tively.

<!-- p.124 -->
98
6 Rerandomization and Regression Adjustment
Remark: Gerber and Green (2012, page 28) discussed a special case of this
problem with n1 = n0.
6.13
Data re-analyses of the Penn Bonus Experiment
Re-analyze the Penn Bonus Experiment data. The analysis in Chapter 5 uses
the treatment indicator, the outcome, and the block indicator. Now we want
to use all other covariates.
Conduct regression adjustments within the strata of the experiment, and
then combine these adjusted estimators to estimate the average causal effect.
Report the point estimator, estimated standard error, and 95% confidence
interval. Compare them with those without regression adjustment.
6.14
Missing outcomes in randomized experiments
The data analysis in Section 6.4 uses a naive imputation method to deal with
missing outcomes. It is somewhat arbitrary.
Impute the missing outcomes under the treatment and control, respec-
tively, based on the observed means. Do the results change?
Impute the missing outcomes under the treatment and control, respec-
tively, based on linear regressions of the observed outcomes on the covariates.
Do the results change?
Do you have other ways to deal with missing outcomes? Justify them and
implement them to analyze the dataset.
6.15
Recommended reading
The title of this chapter is the same as that of Li and Ding (2020), which
studied the roles of rerandomization and regression adjustment in the design
and analysis stages of randomized experiments, respectively.

<!-- p.125 -->
7
Matched-Pairs Experiment
The matched-pairs experiment (MPE) is the most extreme version of the SRE
with only one treated unit and one control unit within each stratum. In this
case, the strata are also called pairs. Although this type of experiment is a
special case of the SRE discussed in Chapter 5, it has its own estimation and
inference strategy. Moreover, it has many new features and it is closely related
to the “matching” strategy in observational studies which will be covered in
Chapter 15 later. So we discuss the MPE here, in its own chapter.
7.1
Design of the experiment and potential outcomes
Consider an experiment with 2n units. If we have predictive covariates to
the outcomes, we can pair units based on the similarity of covariates. With a
scalar covariate, we can order units based on this covariate and then form pairs
based on the adjacent units. With many covariates, we can define pairwise
distances between units and then form pairs based on these distances. In
this case, pair matching can be done using a greedy algorithm or an optimal
nonbipartite matching algorithm. The greedy algorithm pairs the two units
with the smallest distance, drops them from the pool of units, pairs the two
remaining units with the smallest distance, etc. The optimal nonbipartite
matching algorithm divides the 2n units into n pairs of two units to minimize
the sum of the within-pair distances. See Greevy et al. (2004) for more details
of the computational aspect of the MPE. In this chapter, we assume that the
pairs are formed based on the covariates, and discuss the subsequent design
and analysis issues.
Let (i, j) index the unit j in pair i, where i = 1, . . . , n and j = 1, 2.
Unit (i, j) has potential outcomes Yij(1) and Yij(0) under the treatment and
control, respectively. Within each pair, we randomly assign one unit to receive
the treatment and the other to receive the control. Let
Zi =
(
1,
if the first unit receives the treatment,
0,
if the second unit receives the treatment.
We can formally define MPE based on the treatment assignment mechanism.
99
