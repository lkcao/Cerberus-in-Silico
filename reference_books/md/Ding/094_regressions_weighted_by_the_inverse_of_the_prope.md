# III Observational studies > Using the Propensity Score in Regressions for Causal Effects > Regressions weighted by the inverse of the propensity score

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 222-226. Cite as [Ding/094_regressions_weighted_by_the_inverse_of_the_prope.md p.N].

<!-- p.222 -->
196
14 Using the Propensity Score in Regressions for Causal Effects
2.
run OLS of Yi on Zi −ˆe(Xi) to obtain the coefficient of Zi.
Corollary 14.1(1) motivates another two-step estimator for τO:
1.
fit a propensity score model to obtain ˆe(Xi);
2.
run OLS of Yi on (1, Zi, ˆe(Xi), Xi) to obtain the coefficient of Zi.
Although OLS is convenient for obtaining point estimators, the corresponding
standard errors are incorrect due to the uncertainty in the first step estimation
of the propensity score. We can use the bootstrap to approximate the standard
errors.
Robins et al. (1992) discussed many OLS estimators based on the propen-
sity score. The above results seem special cases of their general theory although
they did not point out the connection with the estimand under the overlap
weight, which was resurrected by Li et al. (2018a). Lee (2018) proposed to
regress Y on Z −e(X) from a different perspective without making connec-
tions to the existing results in Robins et al. (1992) and Li et al. (2018a).
Rosenbaum and Rubin (1983b) proposed to estimate the average causal
effect based on the OLS fit of Y on {1, Z, e(X), Ze(X)}. When this outcome
model is correct, their estimator is consistent for the average causal effect.
However, when the model is incorrect, the corresponding estimator has a much
more complicated interpretation. Little and An (2004) suggested constructing
estimators based on the OLS of Y on Z and a flexible function1 of e(X) and
showed it enjoys certain double robustness property. Due to the complexity
of implementation, I omit the discussion.
14.2
Regressions weighted by the inverse of the propen-
sity score
14.2.1
Average causal effect
We first re-examine the Hajek estimator of τ:
ˆτ hajek =
Pn
i=1
ZiYi
ˆe(Xi)
Pn
i=1
Zi
ˆe(Xi)
−
Pn
i=1
(1−Zi)Yi
1−ˆe(Xi)
Pn
i=1
1−Zi
1−ˆe(Xi)
,
which equals the difference between the weighted means of the outcomes in
the treatment and control groups. Numerically, it is identical to the coefficient
of Zi in the following weighted least squares (WLS) of Yi on (1, Zi).
1For example, we can include polynomial terms of e(X) in the regression. Little and An
(2004) suggested using splines.

<!-- p.223 -->
14.2 Regressions weighted by the inverse of the propensity score
197
Proposition 14.1 ˆτ hajek equals ˆβ from the following WLS:
(ˆα, ˆβ) = arg min
α,β
n
X
i=1
wi(Yi −α −βZi)2
with weights
wi =
Zi
ˆe(Xi) +
1 −Zi
1 −ˆe(Xi) =
(
1
ˆe(Xi)
if Zi = 1;
1
1−ˆe(Xi)
if Zi = 0.
(14.1)
Imbens (2004) pointed out the result in Proposition 14.1. I leave it as a
Problem 14.1. By Proposition 14.1, it is convenient to obtain ˆτ hajek based
on WLS. However, due to the uncertainty in the estimated propensity score,
the standard error reported by WLS is incorrect for the true standard error
of ˆτ hajek. The bootstrap provides a convenient approximation to the true
standard error.
Why does the WLS give a consistent estimator for τ? Recall that in the
CRE with a constant propensity score, we can simply use the coefficient of
Zi in the OLS fit of Yi on (1, Zi) to estimate τ. In observational studies,
units have different probabilities of receiving the treatment and control, re-
spectively. If we weight the treated units by 1/e(Xi) and the control units by
1/{1 −e(Xi)}, then both treated and control groups can represent the whole
population. Thus, by weighting, we effectively have a pseudo-randomized ex-
periment. Consequently, the difference between the weighted means is consis-
tent for τ. The numerical equivalence of ˆτ hajek and WLS is not only a fun
numerical fact itself but also useful for motivating more complex estimators
with covariate adjustment. I give one extension below.
Recall that in the CRE, we can use the coefficient of Zi in the OLS fit of Yi
on (1, Zi, Xi, ZiXi) to estimate τ, where the covariates are centered with ¯X =
0. This is Lin (2013)’s estimator which uses covariates to improve efficiency. A
natural extension to observational studies is to estimate τ using the coefficient
of Zi in the WLS fit of Yi on (1, Zi, Xi, ZiXi) with weights defined in (14.1).
Hirano and Imbens (2001) used this estimator in an application. The fully
interacted linear model is equivalent to two separate linear models for the
treated and control groups. If the linear models
E(Y | Z = 1, X) = β10 + βT
1xX,
E(Y | Z = 0, X) = β00 + βT
0xX,
are correctly specified, then both OLS and WLS give consistent estimators
for the coefficients and the estimators of the coefficient of Z are consistent for
τ. More interestingly, the estimator of the coefficient of Z based on WLS is
also consistent for τ if the propensity score model is correct and the outcome
model is incorrect. That is, the estimator based on WLS is doubly robust.
Robins et al. (2007) discussed this property and attributed this result to M.
Joffe’s unpublished paper. I will give more details below.
Let e(Xi, ˆα) be the fitted propensity score and (µ1(Xi, ˆβ1), µ0(Xi, ˆβ0)) be

<!-- p.224 -->
198
14 Using the Propensity Score in Regressions for Causal Effects
the fitted values of the outcome means based on the WLS. The outcome
regression estimator is
ˆτ reg
wls = 1
n
n
X
i=1
µ1(Xi, ˆβ1) −1
n
n
X
i=1
µ0(Xi, ˆβ0)
and the doubly robust estimator for τ is
ˆτ dr
wls = ˆτ reg
wls + 1
n
n
X
i=1
Zi{Yi −µ1(Xi, ˆβ1)}
e(Xi, ˆα)
−1
n
n
X
i=1
(1 −Zi){Yi −µ0(Xi, ˆβ0)}
1 −e(Xi, ˆα)
.
An interesting result is that this doubly robust estimator equals the outcome
regression estimator, which reduces to the coefficient of Zi in the WLS fit of
Yi on (1, Zi, Xi, ZiXi) if we use weights (14.1).
Theorem 14.2 If ¯X = 0 and (µ1(Xi, ˆβ1), µ0(Xi, ˆβ0)) = (ˆβ10 + ˆβT
1xXi, ˆβ00 +
ˆβT
0xXi) based on the WLS fit of Yi on (1, Zi, Xi, ZiXi) with weights (14.1),
then
ˆτ dr
wls = ˆτ reg
wls = ˆβ10 −ˆβ00,
which is the coefficient of Zi in the WLS fit.
Proof of Theorem 14.2: The WLS fit of Yi on (1, Zi, Xi, ZiXi) is equivalent
to two WLS fits based on the treated and control data. Both WLS fits include
intercepts, so the weighted residuals have mean 0 (see (B.5)):
n
X
i=1
Zi(Yi −ˆβ10 −ˆβT
1xXi)
ˆe(Xi)
= 0
and
n
X
i=1
(1 −Zi)(Yi −ˆβ00 −ˆβT
0xXi)
1 −ˆe(Xi)
= 0.
So the difference between ˆτ dr and ˆτ reg is exactly zero. Both reduces to
1
n
n
X
i=1
(ˆβ10 + ˆβT
1xXi) −1
n
n
X
i=1
(ˆβ00 + ˆβT
0xXi)
=
ˆβ10 −ˆβ00 + (ˆβ1x −ˆβ0x)T ¯X
=
ˆβ10 −ˆβ00
with centered covariates. So they both equal the coefficient of Zi in the WLS
fit of Yi on (1, Zi, Xi, ZiXi).
□
Freedman and Berk (2008) discouraged the use of the WLS estimator above
based on some simulation studies. They showed that when the outcome model
is correct, the WLS estimator is worse than the OLS estimator since the WLS
estimator has large variability in their simulation setting with homoskedastic
outcomes. This may not be true in general. When the errors have variance

<!-- p.225 -->
14.2 Regressions weighted by the inverse of the propensity score
199
TABLE 14.1: Regression estimators in CREs and unconfounded observational
studies. The weights wi’s are defined in (14.1). Assume covariates are centered
at ¯X = 0.
CRE
unconfounded observational studies
without X
Yi ∼(1, Zi)
Yi ∼(1, Zi) with weights wi
with X
Yi ∼(1, Zi, Xi, ZiXi)
Yi ∼(1, Zi, Xi, ZiXi) with weights wi
proportional to the inverse of the propensity scores, the WLS estimator will
be more efficient than the OLS estimator.
Freedman and Berk (2008) also showed that the estimated standard error
based on the WLS fit is not consistent for the true standard error because it
ignores the uncertainty in the estimated propensity score. This can be easily
fixed by using the bootstrap to approximate the variance of the WLS estima-
tor.
Nevertheless, Freedman and Berk (2008) found that “weighting may help
under some circumstances” because when the outcome model is incorrect, the
WLS estimator is still consistent if the propensity score model is correct.
I end this section with Table 14.1 summarizing the regression estimators
for causal effects in both randomized experiments and observational studies.
14.2.2
Average causal effect on the treated units
The results for τT parallel those for τ. First, the Hajek estimator for τT
ˆτ hajek
T
= ˆ¯Y (1) −
Pn
i=1 ˆo(Xi)(1 −Zi)Yi
Pn
i=1 ˆo(Xi)(1 −Zi) ,
with ˆo(Xi) = ˆe(Xi)/{1 −ˆe(Xi)}, equals the coefficient of Zi in the following
WLS fit Yi on (1, Zi).
Proposition 14.2 ˆτ hajek
T
is numerically identical to ˆβ in the following WLS:
(ˆα, ˆβ) = arg min
α,β
n
X
i=1
wTi(Yi −α −βZi)2
with weights
wTi = Zi + (1 −Zi)ˆo(Xi) =
(
1
if Zi = 1;
ˆo(Xi)
if Zi = 0.
(14.2)
Similar to Proposition 14.1, Proposition 14.2 is a pure linear algebra result.
I relegate its proof to Problem 14.1.
Second, if we center covariates at ˆ¯X(1) = 0, then we can estimate τT using

<!-- p.226 -->
200
14 Using the Propensity Score in Regressions for Causal Effects
the coefficient of Zi in the WLS fit of Yi on (1, Zi, Xi, ZiXi) with weights
defined in (14.2). Similarly, this estimator equals the regression estimator
ˆτ reg
T,wls = ˆ¯Y (1) −1
n1
n
X
i=1
Ziµ0(Xi, ˆβ0),
which also equals the doubly robust estimator
ˆτ dr
T,wls = ˆτ reg
T,wls −1
n1
n
X
i=1
ˆo(Xi)(1 −Zi){Yi −µ0(Xi, ˆβ0)}.
Theorem 14.3 If ˆ¯X(1) = 0 and µ0(Xi, ˆβ0) = ˆβ00 + ˆβT
0xXi based on the WLS
fit of Yi on (1, Zi, Xi, ZiXi) with weights (14.2), then
ˆτ dr
T,wls = ˆτ reg
T,wls = ˆβ10 −ˆβ00,
which is the coefficient of Zi in the WLS fit.
Proof of Theorem 14.3: Based on the WLS fits in the treatment and control
groups, we have
n
X
i=1
Zi(Yi −ˆβ10 −ˆβT
1xXi)
=
0,
(14.3)
n
X
i=1
ˆo(Xi)(1 −Zi)(Yi −ˆβ00 −ˆβT
0xXi)
=
0.
(14.4)
The second result (14.4) ensures that ˆτ dr
T,wls = ˆτ reg
T,wls. Both reduces to
ˆ¯Y (1) −1
n1
n
X
i=1
Zi(ˆβ00 + ˆβT
0xXi) = 1
n1
n
X
i=1
Zi(Yi −ˆβ00 −ˆβT
0xXi).
With covariates centered at ˆ¯X(1) = 0, the first result (14.3) implies that
ˆ¯Y (1) = ˆβ10 which further simplifies the estimator to ˆβ10 −ˆβ00.
□
14.3
Homework problems
14.1
Hajek estimators as WLS estimators
Prove Propositions 14.1 and 14.2.
Remark: These are special cases of Problem B.3 on the univariate WLS.
