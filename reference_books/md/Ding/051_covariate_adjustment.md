# II Randomized experiments > Matched-Pairs Experiment > Covariate adjustment

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 131-134. Cite as [Ding/051_covariate_adjustment.md p.N].

<!-- p.131 -->
7.4 Covariate adjustment
105
random variable W. Use it in the following steps 2 and 5, we have
n(n −1)E( ˆV )
=
E
( n
X
i=1
(ˆτi −ˆτ)2
)
=
E
 n
X
i=1
ˆτ 2
i −nˆτ 2
!
=
n
X
i=1
{var(ˆτi) + τ 2
i } −n{var(ˆτ) + τ 2}
=
n
X
i=1
var(ˆτi) −nvar(ˆτ) +
n
X
i=1
τ 2
i −nτ 2
=
n2var(ˆτ) −nvar(ˆτ) +
n
X
i=1
(τi −τ)2.
Therefore,
E( ˆV ) = var(ˆτ) + {n(n −1)}−1
n
X
i=1
(τi −τ)2 ≥var(ˆτ).
□
Similar to the discussions for other experiments, the Neymanian approach
relies on the large-sample approximation:
ˆτ −τ
p
var(ˆτ)
→N(0, 1)
in distribution if n →∞and some regularity conditions hold. Due to the
over-estimation of the variance, the Wald-type confidence interval
ˆτ ± z1−α/2
p
ˆV
covers τ with probability at least 1 −α.
Both the point estimator ˆτ and the variance estimator ˆV can be conve-
niently obtained by OLS, as shown in the proposition below.
Proposition 7.1 ˆτ and ˆV are identical to the coefficient and variance es-
timator of the intercept from the OLS fit of the vector (ˆτ1, . . . , ˆτn)T on the
intercept only.
I leave the proof of Proposition 7.1 as Problem 7.3.
7.4
Covariate adjustment
Although we have matched on covariates in the design stage, it is possible that
the matching is not perfect (Xi1 ̸= Xi2) and sometimes we have additional

<!-- p.132 -->
106
7 Matched-Pairs Experiment
covariates beyond those used in the pair-matching stage. In those cases, we
can adjust for the covariates to further improve estimation efficiency. Assume
that each unit (i, j) has covariates Xij. Similar to the discussion in the CRE,
there are two general strategies of covariate adjustment in the MPE.
7.4.1
FRT
I start with the covariate-adjusted FRT in the MPE. In parallel with Defini-
tion 6.2, we can construct test statistics based on the residuals from a model
fitting of the outcome on the covariates, since those residuals are fixed num-
bers under the sharp null hypothesis. A canonical choice is to fit OLS of all
observed Yij’s on Xij’s to obtain the residuals ˆεij’s. We can then construct
test statistics pretending that the ˆεij’s are the observed outcomes. Rosenbaum
(2002a) advocated this strategy in particular to the MPE.
In parallel with Definition 6.3, we can directly use some coefficients from
model fitting as the test statistics. The discussion in the next subsection will
suggest a choice of the test statistic for this strategy.
7.4.2
Regression adjustment
I now focus on estimating τ. We can compute the within-pair differences in
covariates ˆτX,i and their average ˆτX in the same way as the outcome. We can
show that
E(ˆτX,i) = 0,
E(ˆτX) = 0,
and
cov(ˆτX) = n−2
n
X
i=1
ˆτX,iˆτT
X,i.
In a realized MPE, cov(ˆτX) is not zero unless all the ˆτX,i’s are zero. With an
unlucky draw of (Z1, . . . , Zn), it is possible that ˆτX differs substantially from
zero. Similar to the discussion under the CRE in Chapter 6.2.2.3, adjusting for
the imbalance of the covariate means is likely to improve estimation efficiency.
Similar to the discussion in Section 6.2.2.3, we can consider a class of
estimators indexed by γ:
ˆτ(γ) = ˆτ −γTˆτX
which has mean 0 for any fixed γ. We want to choose γ to minimize the
variance of ˆτ(γ). Its variance is a quadratic function of γ:
var{ˆτ(γ)}
=
var(ˆτ −γTˆτX)
=
var(ˆτ) + γTcov(ˆτX)γ −2γTcov(ˆτX, ˆτ),
which is minimized at
˜γ = cov(ˆτX)−1cov(ˆτX, ˆτ).

<!-- p.133 -->
7.4 Covariate adjustment
107
We have obtained the formula for cov(ˆτX) in the above, which can also be
written as
cov(ˆτX) = n−2
n
X
i=1
|ˆτX,i||ˆτX,i|T,
where |·| denotes the component-wise absolute value of a vector. So cov(ˆτX) is
fixed and known from the observed data. However, cov(ˆτX, ˆτ) depends on un-
known potential outcomes. Fortunately, we can obtain an unbiased estimator
for it, as shown in Theorem 7.2 below.
Theorem 7.2 An unbiased estimator for cov(ˆτX, ˆτ) is
ˆθ = {n(n −1)}−1
n
X
i=1
(ˆτX,i −ˆτX)(ˆτi −ˆτ).
The proof of Theorem 7.2 is similar to that of Theorem 7.1. I leave it to
Problem 7.2.
Therefore, we can estimate the optimal coefficient ˜γ by
ˆγ
=
 
n−2
n
X
i=1
ˆτX,iˆτT
X,i
!−1 (
{n(n −1)}−1
n
X
i=1
(ˆτX,i −ˆτX)(ˆτi −ˆτ)
)
≈
 n
X
i=1
(ˆτX,i −ˆτX)(ˆτX,i −ˆτX)T
!−1
n
X
i=1
(ˆτX,i −ˆτX)(ˆτi −ˆτ),
which is approximately the coefficient of the ˆτX,i in the OLS fit of the ˆτi’s on
the ˆτX,i’s with an intercept. The final estimator is
ˆτadj = ˆτ(ˆγ) = ˆτ −ˆγTˆτX,
which, by the property of OLS, is approximately the intercept in the OLS fit
of the ˆτi’s on the ˆτX,i’s with an intercept.
A conservative variance estimator for ˆτadj is then
ˆVadj
=
ˆV + ˆγTcov(ˆτX)ˆγ −2ˆγTˆθ
=
ˆV −ˆθTcov(ˆτX)−1ˆθ.
A subtle technical issue is whether ˆτ(ˆγ) has the same optimality as ˆτ(˜γ).
We have encountered a similar issue in the discussion of Lin (2013)’s estimator.
With large samples, we can show ˆτ(ˆγ)−ˆτ(˜γ) = −(ˆγ −˜γ)TˆτX is of higher order
since it is the product of two “small” terms ˆγ −˜γ and ˆτX.
Moreover, Fogarty (2018b) discussed the asymptotically equivalent regres-
sion formulation of the above covariate-adjusted procedure and gave a rigorous
proof for the associated CLT. I summarize the regression formulation below
without giving the regularity conditions.

<!-- p.134 -->
108
7 Matched-Pairs Experiment
Proposition 7.2 Under the MPE, the covariate-adjusted estimator ˆτadj and
the associated variance estimator ˆVadj can be conveniently approximated by
the intercept and the associated variance estimator from the OLS fit of the
vector of the ˆτi’s on the 1’s and the matrix of the ˆτX,i’s.
I leave the proof of Proposition 7.2 as Problem 7.3. Interestingly, neither
Proposition 7.1 nor 7.2 requires the EHW correction of the variance estima-
tor. See Fogarty (2018b) for more technical details. Because we reduce the
data from the MPE to the within-pair differences, it is unnecessary to cen-
ter the covariates, which is different from the implementation of Lin (2013)’s
estimator under the CRE.
7.5
Examples
7.5.1
Darwin’s data comparing cross-fertilizing and self-
fertilizing on the height of corns
This is a classical example from Fisher (1935). It contains 15 pairs of corns with
either cross-fertilizing or self-fertilizing, with the height being the outcome.
The R package HistData provides the original data, where cross and self are
the heights under cross-fertilizing and self-fertilizing, respectively, and diff
denotes their difference.
> library("HistData")
> ZeaMays
pair pot
cross
self
diff
1
1
1 23.500
17.375
6.125
2
2
1 12.000
20.375
-8.375
3
3
1 21.000
20.000
1.000
4
4
2 22.000
20.000
2.000
5
5
2 19.125
18.375
0.750
6
6
2 21.500
18.625
2.875
7
7
3 22.125
18.625
3.500
8
8
3 20.375
15.250
5.125
9
9
3 18.250
16.500
1.750
10
10
3 21.625
18.000
3.625
11
11
3 23.250
16.250
7.000
12
12
4 21.000
18.000
3.000
13
13
4 22.125
12.750
9.375
14
14
4 23.000
15.500
7.500
15
15
4 12.000
18.000
-6.000
In total, the MPE has 215 = 32768 possible treatment assignment which
is a tractable number in R. The following function can enumerate all possible
treatment assignments for the MPE:
