# II Randomized experiments > Rerandomization and Regression Adjustment > Final remarks

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 121-122. Cite as [Ding/045_final_remarks.md p.N].

<!-- p.121 -->
6.6 Final remarks
95
6.5
Final remarks
ReM uses the Mahalanobis distance as the balance criterion. We can consider
general rerandomization with the balance criterion defined as a function of
Z and X. For example, we can use the following criterion based on marginal
tests for all coordinates of Xi = (xi1, . . . , xiK)T. We accept Z if and only if

ˆτxk
q
n
n1n0 S2
xk

≤a
(k = 1, . . . , K)
(6.13)
for some predetermined constant a > 0, where S2
xk is the finite-population
variance of covariate xik. For example, a is some upper quantile of a stan-
dard Normal distribution. See Zhao and Ding (2021b) for the theory for the
rerandomization based on criterion (6.13) as well as other criteria.
With a continuous outcome, Fisher’s ANCOVA has been the standard
approach for many years. Lin (2013)’s improvement has better theoretical
properties even when the linear model is misspecified. With a binary outcome,
it is common to use the coefficient of the treatment in the logistic regression of
the observed outcome on the intercept, the treatment indicator, and covariates
to estimate the causal effects. However, Freedman (2008c) showed that this
logistic regression does not have nice properties under the potential outcomes
framework. Even if the logistic model is correct, the coefficient estimates the
conditional odds ratio (see Chapter B.6) which may not be the parameter of
interest; when the logistic model is incorrect, it is even harder to interpret
the coefficient. From the discussion above, if the parameter of interest is the
average causal effect, we can still use Lin (2013)’s estimator to analyze the
binary outcome data in the CRE. Guo and Basse (2023) extend Lin (2013)’s
theory to allow for using generalized linear models to construct estimators for
the average causal effect under the potential outcomes framework.
Other extensions of Lin (2013)’s theory focus on high dimensional covari-
ates. Bloniarz et al. (2016) focus on the regime with many covariates than the
sample size, and suggest replacing the OLS fits with the least absolute shrink-
age and selection operator (LASSO) fits (Tibshirani, 1996) of the outcome on
the intercept, the treatment, covariates and their interactions. Lei and Ding
(2021) focus on the regime with a diverging number of covariates without as-
suming sparsity, and under certain regularity conditions, they show that Lin
(2013)’s estimator is still consistent and asymptotically Normal. Wager et al.
(2016) propose to use machine learning methods to analyze high dimensional
experimental data.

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
