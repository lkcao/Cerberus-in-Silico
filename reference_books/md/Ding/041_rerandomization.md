# II Randomized experiments > Rerandomization and Regression Adjustment > Rerandomization

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 107-111. Cite as [Ding/041_rerandomization.md p.N].

<!-- p.107 -->
6
Rerandomization and Regression
Adjustment
Stratification and post-stratification in Chapter 5 are duals for discrete co-
variates in the design and analysis of randomized experiments. How should
we deal with multidimensional, possibly continuous, covariates? We can dis-
cretize continuous covariates, but this is not an ideal strategy with many
covariates. Rerandomization and regression adjustment are duals for general
covariates, which are the topics for this chapter.
The following table summarizes the topics of Chapters 5 and 6:
design
analysis
discrete covariate
stratification
post-stratification
general covariate
rerandomization
regression adjustment
6.1
Rerandomization
6.1.1
Experimental design
Again we consider a finite population of n experimental units, where n1 of
them receive the treatment and n0 of them receive the control. Let Z =
(Z1, . . . , Zn) be the treatment vector for these units. Unit i has covariate
Xi ∈RK which can have continuous or binary components. Concatenate
them as an n × K covariate matrix X = (X1, . . . , Xn)T and center them at
mean zero ¯X = n−1 Pn
i=1 Xi = 0 to simplify the presentation.
The CRE balances the covariates in the treatment and control groups on
average, for instance, the difference in means of the covariates
ˆτX = n−1
1
n
X
i=1
ZiXi −n−1
0
n
X
i=1
(1 −Zi)Xi
has mean zero under the CRE. However, it can result in undesired covariate
balance across the treatment and control groups in the realized treatment
allocation, that is, the realized value of ˆτX is often not zero. Using the vector
form of Neyman (1923) in Problem 4.6 before, we can show that
cov(ˆτX) = 1
n1
S2
X + 1
n0
S2
X =
n
n1n0
S2
X,
81

<!-- p.108 -->
82
6 Rerandomization and Regression Adjustment
where S2
X = (n −1)−1 Pn
i=1 XiXT
i is the finite-population covariance matrix
of the covariates. The following Mahalanobis distance measures the difference
between the treatment and control groups:
M = ˆτT
Xcov(ˆτX)−1ˆτX = ˆτT
X

n
n1n0
S2
X
−1
ˆτX.
(6.1)
Technically, the above formula for M in (6.1) is meaningful only if S2
X is in-
vertible, which means that the columns of the covariate matrix X are linearly
independent. If a column can be represented by a linear combination of other
columns, it is redundant and should be dropped before the experiment. A nice
feature of M is that it is invariant under non-degenerate linear transforma-
tions of X. Lemma 6.1 below summarizes the result with the proof relegated
to Problem 6.2.
Lemma 6.1 M in (6.1) remains the same if we transform Xi to b0 + BXi
for all units i = 1, . . . , n where b0 ∈RK and B ∈RK×K is invertible.
The finite population CLT (Li and Ding, 2017) ensures that with large n,
the Mahalanobis distance M is approximately χ2
K under the CRE. Therefore,
it is likely that M has a large realized value under the CRE with asymptotic
mean K and variance 2K. Rerandomization avoids covariate imbalance by
discarding the treatment allocations with large values of M. Below I give
a formal definition of the rerandomization using the Mahalanobis distance
(ReM), which was proposed by Cox (1982) and further studied by Morgan
and Rubin (2012).
Definition 6.1 (ReM) Draw Z from CRE and accept it if and only if
M ≤a,
for some predetermined constant a > 0.
The problem of choosing a is similar to the problem of choosing the num-
ber of strata in the SRE, which is non-trivial in practice. At one extreme,
a = ∞, we just conduct the CRE. At the other extreme, a = 0, there are very
few feasible treatment allocations, and consequently, the experiment has little
randomness, rendering randomization-based inference useless. As a compro-
mise, we choose a small but not extremely small a, for example, a = 0.001 or
some upper quantile of a χ2
K distribution.
ReM has many desirable properties. As mentioned above, it is invariant
to linear transformations of the covariates. Moreover, it has nice geometric
properties and elegant mathematical theory. This chapter will focus on ReM.
6.1.2
Statistical inference
An important question is how to analyze the data under ReM. Bruhn and
McKenzie (2009) and Morgan and Rubin (2012) argued that we can always

<!-- p.109 -->
6.1 Rerandomization
83
use the FRT as long as we simulate Z under the constraint M ≤a. This
always yields finite-sample exact p-values under the sharp null hypothesis.
See Problem 6.1.
It is a challenging problem to derive the finite sample properties of ReM
without assuming the sharp null hypothesis. Instead, Li et al. (2018b) derived
the asymptotic distribution of the difference in means of the outcome ˆτ under
ReM and the regularity conditions below.
Condition 6.1 As n →∞,
1. n1/n and n0/n have positive limits;
2. the finite population covariance of {Xi, Yi(1), Yi(0), τi} has a fi-
nite limit;
3. max1≤i≤n{Yi(1)−¯Y (1)}2/n →0, max1≤i≤n{Yi(0)−¯Y (0)}2/n →
0, and max1≤i≤n XT
i Xi/n →0,
Below is the main theorem for ReM, which relies on additional notation.
Let
LK,a ∼D1 | DTD ≤a
where D = (D1, . . . , DK) follows a K-dimensional standard Normal distribu-
tion; let ε follow a univariate standard Normal distribution; LK,a
ε.
Theorem 6.1 Under ReM with M ≤a and Condition 6.1, we have1
ˆτ −τ
·∼
p
var(ˆτ)
n√
R2LK,a +
p
1 −R2ε
o
,
where
var(ˆτ) = S2(1)
n1
+ S2(0)
n0
−S2(τ)
n
is Neyman (1923)’s variance formula proved in Chapter 4, and
R2 = corr2(ˆτ, ˆτX)
is the squared multiple correlation coefficient (see Section A.1.1 for the defi-
nition) between ˆτ and ˆτX under the CRE.
Although the proof of Li et al. (2018b) is technical, the asymptotic distri-
bution in Theorem 6.1 has a clear geometric interpretation, as shown in Figure
6.1. It shows that ˆτ decomposes into a component that is a linear combination
of ˆτX and a component that is orthogonal to ˆτX. Geometrically, cos2 θ = R2,
where θ is the angle between ˆτ and ˆτX. ReM affects the first component but
does not change the second component. The truncated Normal distribution
LK,a is due to the restriction of ReM on the first component.
1The notation “A ·∼B” means that A and B have the same asymptotic distributions.

<!-- p.110 -->
84
6 Rerandomization and Regression Adjustment
FIGURE 6.1: Geometry of the asymptotic distribution of ˆτ under ReM
When a = ∞, the asymptotic distribution simplifies to the one under the
CRE:
ˆτ −τ
·∼
p
var(ˆτ)ε.
When the threshold a is close to zero, the asymptotic distribution simplifies
to
ˆτ −τ
·∼
p
var(ˆτ)(1 −R2)ε;
see Wang and Li (2022) for a rigorous proof. So with a small threshold a, the
efficiency gain due to ReM depends on R2, which has the following equivalent
form.
Proposition 6.1 Under the CRE, we have
R2 = corr2(ˆτ, ˆτX) = n−1
1 S2(1 | X) + n−1
0 S2(0 | X) −n−1S2(τ | X)
n−1
1 S2(1) + n−1
0 S2(0) −n−1S2(τ)
,
where {S2(1), S2(0), S2(τ)} are the finite population variances of {Yi(1), Yi(0), τi}n
i=1,
and {S2(1 | x), S2(0 | x), S2(τ | x)} are the corresponding finite population
variances of their linear projections on (1, Xi); see Section B.2 for the defi-
nition of linear projections. Under the constant causal effect assumption with
τi = τ, the R2 reduces to S2(0 | X)/S2(0), the finite population squared mul-
tiple correlation between Yi(0) and Xi.
I leave the proof of Proposition 6.1 to Problem 6.4.
When 0 < a < ∞, the asymptotic distribution of ˆτ has a more complicated
form and is more concentrated at τ and thus the difference in means ˆτ is more
precise under ReM than under the CRE.
If we ignore the design of ReM and still use the confidence interval based
on Neyman (1923)’s variance formula and the Normal approximation, it is

<!-- p.111 -->
6.2 Regression adjustment
85
overly conservative and overcovers τ even if the individual causal effects are
constant. Li et al. (2018b) proposed to construct confidence intervals based on
Theorem 6.1. We omit the discussion here but will come back to the inference
issue in Section 6.3.
6.2
Regression adjustment
What if we do not conduct rerandomization in the design stage but want
to adjust for covariate imbalance in the analysis stage of the CRE? We will
discuss several regression adjustment strategies.
6.2.1
Covariate-adjusted FRT
The covariates X are all fixed, and furthermore, under H0f, the observed
outcomes are all fixed. Therefore, we can simulate the distribution of any test
statistic T = T(Z, Y , X) and calculate the p-value. The basic idea of the FRT
remains the same in the presence of additional covariates.
There are two general strategies to construct the test statistic. Problem 3.6
before hints at both of them. I summarize them below, using the terminology
from Zhao and Ding (2021a).
Definition 6.2 (pseudo-outcome strategy for covariate-adjusted FRT)
We can construct the test statistic based on residuals from fitted statistical
models. We can regress Yi on Xi to obtain residual ˆεi, and then treat ˆεi as the
pseudo outcome to construct test statistics.
Definition 6.3 (model-output strategy for covariate-adjusted FRT)
We can use a regression coefficient as a test statistic. We can regress Yi on
(Zi, Xi) to obtain the coefficient of Zi as the test statistic.
In the pseudo-outcome strategy in Definition 6.2, the regression of Yi on Xi
should not include the treatment Zi because we want to ensure that the pseudo
outcome satisfies H0f if the original outcome satisfies H0f. In the model-
output strategy in Definition 6.3, the regression of Yi on (Zi, Xi) includes
the treatment Zi because we want to use the coefficient of Zi to measure
the deviation from H0f. Computationally, in strategy one, we only need to
run regression once, whereas in strategy two, we need to run regression many
times.
In the above, “regression” is a generic term, which can be linear regression,
logistic regression, or even machine learning algorithms. The FRT with any
test statistics from these two strategies will be finite-sample exact under H0f
although they differ under alternative hypotheses. The rest of this section will
review some test statistics based on OLS.
