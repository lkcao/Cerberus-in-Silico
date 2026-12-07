# V Instrumental variables > An Experimental Perspective of the Instrumental Variable > Covariates

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 313-314. Cite as [Ding/135_covariates.md p.N].

<!-- p.313 -->
21.3 Covariates
287
21.3
Covariates
21.3.1
Covariate adjustment in the CRE
We now consider completely randomized experiments with covariates and as-
sume
Z
{D(1), D(0), Y (1), Y (0), X}.
With covariates X, we can obtain Lin (2013)’s estimators ˆτD,L and ˆτY,L for
both D and Y , resulting in ˆτc,L = ˆτY,L/ˆτD,L. We can approximate the asymp-
totic variance of ˆτc,L using the bootstrap. The following functions can calculate
the point estimator ˆτc,Lp and the standard error based on the bootstrap.
## covariate
adjustment in IV analysis
IV_Lin = function(Z, D, Y, X)
{
X
= scale(as.matrix(X))
tau_D = lm(D ~ Z + X + Z*X)$coef [2]
tau_Y = lm(Y ~ Z + X + Z*X)$coef [2]
CACE
= tau_Y/tau_D
c(tau_D, tau_Y, CACE)
}
##IV_adj se via the
bootstrap
IV_Lin_bootstrap = function(Z, D, Y, X, n.boot = 200)
{
X
= scale(as.matrix(X))
est
= IV_Lin(Z, D, Y, X)
CACEboot
= replicate(n.boot , {
id.boot = sample (1: length(Z), replace = TRUE)
IV_Lin(Z[id.boot], D[id.boot], Y[id.boot], X[id.boot , ])[3]
})
c(est[3], sd(CACEboot ))
}
21.3.2
Covariates in conditional randomization or uncon-
founded observational studies
If randomization holds conditionally, i.e.,
Z
{D(1), D(0), Y (1), Y (0)} | X,
then we must adjust for covariates to avoid bias. The analysis is also straight-
forward since we already have discussed many estimators in Part III for esti-
mating the effects of Z on D and Y , respectively. We can just use them in the

<!-- p.314 -->
288
21 An Experimental Perspective of the Instrumental Variable
ratio formula ˆτc = ˆτY /ˆτD and use the bootstrap to approximate the asymp-
totic variance. I do not implement the corresponding estimator and variance
estimator but relegate it as Problem 21.8.
21.4
Weak IV
21.4.1
Some simulation
Even if τD > 0, there is a positive probability that ˆτD is zero, so the variance
of ˆτc is infinity (see Problem 21.1). The variance from the Normal approxima-
tion discussed before is not the variance of ˆτc but rather the variance of its
asymptotic distribution. This is a subtle technical point. When τD is close to
0, which is referred to as the weak IV case, the ratio estimator ˆτc = ˆτY /ˆτD
has poor finite-sample properties. In this scenario, ˆτc has finite-sample bias
and non-Normal asymptotic distribution, and the corresponding Wald-type
confidence intervals have poor coverage properties4. In the simple case with
a binary outcome Y , we know that τY must be bounded between −1 and 1,
but there is no guarantee that ˆτc is bounded between −1 and 1.
Figures 21.1a and 21.1b show the histograms of ˆτc and ˆτc,L over simulation
with different πc. I leave the detailed data-generating processes to the R code.
From the figures, the distributions of the estimators ˆτc and ˆτc,L are far from
Normal when πc equals 0.2 and 0.1. Statistical inference based on asymptotic
Normality is unlikely to be reliable.
21.4.2
A procedure robust to weak IV
How do we deal with a weak IV? From a testing perspective, there is an
easy solution. Because τc = τY /τD, so the following two null hypotheses are
equivalent:
H0 : τc = 0 ⇐⇒H′
0 : τY = 0
if τD > 0. Therefore, we simply test H′
0, i.e., the average causal effect of Z on
Y is zero. This echoes our discussion in Section 21.2.2 about the relationship
between the ITT analysis and the IV analysis.
From an estimation perspective, we can focus on the confidence inter-
val although the point estimator has poor finite-sample properties. Because
τc = τY /τD, this is similar to the classical Fieller–Creasy problem in statis-
tics. Below we discuss a strategy for constructing confidence intervals for τc
4The theory often assumes that τD has the order n−1/2. Under this regime, the propor-
tion of compliers goes to 0 as n goes to infinity. The IV method can only identify a subgroup
average causal effect with the proportion shrinking to 0. This is a contrived regime for the-
oretical analysis. It is hard to justify this assumption in practice. The following discussion
does not assume it.
