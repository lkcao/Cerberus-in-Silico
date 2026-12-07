# III Observational studies > Using the Propensity Score in Regressions for Causal Effects > Regressions with the propensity score as a covariate

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 219-222. Cite as [Ding/093_regressions_with_the_propensity_score_as_a_covar.md p.N].

<!-- p.219 -->
14
Using the Propensity Score in Regressions
for Causal Effects
Since Rosenbaum and Rubin (1983b)’s seminal paper, many creative uses of
the propensity score have appeared in the literature (e.g., Bang and Robins,
2005; Robins et al., 2007; Van der Laan and Rose, 2011; Vansteelandt and
Daniel, 2014). This chapter discusses two simple methods to use the propensity
score:
1.
including the propensity score as a covariate in regressions;
2.
running regressions weighted by the inverse of the propensity score.
I choose to focus on these two methods because of the following reasons:
1.
they are easy to implement, and involve only standard statistical
software packages for regressions;
2.
their properties are comparable to many more complex methods;
3.
they can be easily extended to allow for flexible statistical models
including machine learning algorithms.
14.1
Regressions with the propensity score as a covariate
By Theorem 11.1, if ignorability holds conditioning on X, then it also holds
conditioning on e(X):
Z
{Y (1), Y (0)} | e(X).
Analogous to (10.6), τ is also nonparametrically identified by
τ = E
h
E{Y | Z = 1, e(X)} −E{Y | Z = 0, e(X)}
i
,
which motivates methods based on regressions of Y on Z and e(X).
The simplest regression specification is the OLS fit of Y on {1, Z, e(X)},
with the coefficient of Z as an estimator, denoted by τe. For simplicity, I will
discuss the population OLS:
arg min
a,b,c E{Y −a −bZ −ce(X)}2
193

<!-- p.220 -->
194
14 Using the Propensity Score in Regressions for Causal Effects
with τe defined as the coefficient of Z. It is consistent for τ if we have a
correct propensity score model and the outcome model is indeed linear in Z
and e(X). The more interesting result is that τe estimates τO introduced in
Chapter 13.4 if we have a correct propensity score model even if the outcome
model is completely misspecified.
Theorem 14.1 If Z
{Y (1), Y (0)} | X, then the coefficient of Z in the pop-
ulation OLS fit of Y on {1, Z, e(X)} equals
τe = τO = E{hO(X)τ(X)}
E{hO(X)}
,
recalling that hO(X) = e(X){1 −e(X)} and τ(X) = E{Y (1) −Y (0) | X}.
An unusual feature of Theorem 14.1 is that the overlap condition is not
needed anymore. Even if some units have propensity score e(X) equaling 0 or
1, their associated weight e(X){1 −e(X)} is zero so they do not contribute
anything to the final parameter τO.
Proof of Theorem 14.1: I will use the FWL theorem reviewed in Section
B.3 to prove Theorem 14.1. By the FWL theorem, we can obtain τe in two
steps:
1.
we obtain the residual ˜Z from the OLS fit of Z on {1, e(X)};
2.
we obtain τe from the OLS fit of Y on ˜Z.
We can use the result on covariance in Chapter A.1.5 to simplify the coef-
ficient of e(X) in the OLS fit of Z on {1, e(X)} is
cov{Z, e(X)}
var{e(X)}
=
E[cov{Z, e(X) | X}] + cov{E(Z | X), e(X)}
var{e(X)}
=
0 + var{e(X)}
var{e(X)}
= 1,
so the intercept is E(Z) −E{e(X)} = 0 and the residual is ˜Z = Z −e(X).
This makes sense since Z −e(X) is uncorrelated with any function of X.
Therefore, we can obtain τe from the univariate OLS fit of Y on a centered
variable Z −e(X):
τe = cov{Z −e(X), Y }
var{Z −e(X)} .
The denominator simplifies to
var{Z −e(X)}
=
E{Z −e(X)}2
=
E{Z + e(X)2 −2Ze(X)}
=
E{e(X) + e(X)2 −2e(X)2}
=
E{hO(X)}.

<!-- p.221 -->
14.1 Regressions with the propensity score as a covariate
195
The numerator simplifies to
cov{Z −e(X), Y }
=
E[{Z −e(X)}Y ]
=
E[{Z −e(X)}ZY (1)] + E[{Z −e(X)}(1 −Z)Y (0)]
(by Y = ZY (1) + (1 −Z)Y (0))
=
E[{Z −Ze(X)}Y (1)] −E[e(X)(1 −Z)Y (0)]
=
E[Z{1 −e(X)}Y (1)] −E[e(X)(1 −Z)Y (0)]
=
E[e(X){1 −e(X)}µ1(X)] −E[e(X){1 −e(X)}µ0(X)]
(tower property and ignorability)
=
E{hO(X)τ(X)}.
The conclusion follows.
□
From the proof of Theorem 14.1, we can simply run the OLS of Y on the
centered treatment Z −e(X). Lee (2018) proposed this procedure. Moreover,
we can also include X in the OLS fit which may improve efficiency in finite
samples. However, this does not change the estimand, which is still τO. I
summarize these two results in the corollary below.
Corollary 14.1 If Z
{Y (1), Y (0)} | X, then
(1) the coefficient of Z −e(X) in the population OLS fit of Y on
Z −e(X) or {1, Z −e(X)} equals τO;
(2) the coefficient of Z
in the population OLS fit of Y
on
{1, Z, e(X), X} equals τO.
Proof of Corollary 14.1: (1) The first result is an intermediate step in
the proof of Theorem 14.1. The second result holds because regressing Y on
Z −e(X) or {1, Z −e(X)} does not change the coefficient of Z −e(X) since
it has mean zero.
(2) We can use the FWL theorem again. We can first obtain the residual
from the population OLS of Z on {1, e(X), X}, which is Z −e(X) because
Z −e(X) = Z −0 −1 · e(X) −0TX
and Z −e(X) is uncorrelated with any functions of X. Then the coefficient of
Z in the population OLS fit of Y on {1, Z, e(X), X} equals the coefficient of
Z in the population OLS fit of Y on Z −e(X).
□
Theorem 14.1 motivates a two-step estimator for τO:
1.
fit a propensity score model to obtain ˆe(Xi);
2.
run OLS of Yi on (1, Xi, ˆe(Xi)) to obtain the coefficient of Zi.
Corollary 14.1(1) motivates a two-step estimator for τO:
1.
fit a propensity score model to obtain ˆe(Xi);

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
