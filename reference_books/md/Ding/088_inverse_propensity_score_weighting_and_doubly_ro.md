# III Observational studies > The Average Causal Effect on the Treated Units and Other Estimands > Inverse propensity score weighting and doubly robust estimation of T

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 209-212. Cite as [Ding/088_inverse_propensity_score_weighting_and_doubly_ro.md p.N].

<!-- p.209 -->
13.2 Inverse propensity score weighting and doubly robust estimation of τT 183
Example 13.2 The identification formula depends only on E(Y | Z = 0, X),
so we need only to specify a model for the control units. When this model is
linear,
E(Y | Z = 0, X) = β0|0 + βT
x|0X,
we have
τT
=
E(Y | Z = 1) −E(β0|0 + βT
x|0X | Z = 1)
=
E(Y | Z = 1) −β0|0 −βT
x|0E(X | Z = 1).
If we run OLS with only the control units to obtain (ˆβ0|0, ˆβx|0), then the esti-
mator is
ˆτT = ˆ¯Y (1) −ˆβ0|0 −ˆβT
x|0 ˆ¯X(1).
Using the property of the OLS (see B.5), we have
ˆ¯Y (0) = ˆβ0|0 + ˆβT
x|0 ˆ¯X(0).
Therefore, the above estimator reduces to
ˆτT =
n ˆ¯Y (1) −ˆ¯Y (0)
o
−ˆβT
x|0
n ˆ¯X(1) −ˆ¯X(0)
o
,
which is similar to (??) with a different coefficient for the difference in means
of the covariates.
As an algebraic fact, we can show that this estimator equals the coefficient
of Z in the OLS fit of the outcome on the treatment, covariates, and their
interactions, with the covariates centered as Xi −ˆ¯X(1). See Problem 13.2 for
more details.
13.2
Inverse propensity score weighting and doubly ro-
bust estimation of τT
Theorem 13.2 Under Assumption 13.1, we have
E{Y (0) | Z = 1} = E
e(X)
e
1 −Z
1 −e(X)Y

(13.2)
and
τT = E(Y | Z = 1) −E
e(X)
e
1 −Z
1 −e(X)Y

,
(13.3)
where e = pr(Z = 1) is the marginal probability of the treatment.

<!-- p.210 -->
18413 The Average Causal Effect on the Treated Units and Other Estimands
Proof of Theorem 13.2: The left-hand side of (13.2) equals
E{Y (0) | Z = 1}
=
E{ZY (0)}/e
=
E

E(Z | X)E{Y (0) | X}

/e
=
E

e(X)E{Y (0) | X}

/e.
The right-hand side of (13.2) equals
E
e(X)
e
1 −Z
1 −e(X)Y

=
E

E
e(X)
e
1 −Z
1 −e(X)Y (0) | X

=
E

e(X)
e{1 −e(X)}E {(1 −Z)Y (0) | X}

=
E

e(X)
e{1 −e(X)}E(1 −Z | X)E {Y (0) | X}

=
E

e(X)E{Y (0) | X}

/e.
So (13.2) holds.
□
We have two IPW estimators
ˆτ ht
T = ˆ¯Y (1) −n−1
1
n
X
i=1
ˆo(Xi)(1 −Zi)Yi
and
ˆτ hajek
T
= ˆ¯Y (1) −
Pn
i=1 ˆo(Xi)(1 −Zi)Yi
Pn
i=1 ˆo(Xi)(1 −Zi) ,
where ˆo(Xi) = ˆe(Xi)/{1 −ˆe(Xi)} is the fitted odds of the treatment given
covariates.
We also have a doubly robust estimator for E{Y (0) | Z = 1} which com-
bines the propensity score and the outcome models. Define
˜µdr
0T = E [o(X, α)(1 −Z){Y −µ0(X, β0)} + Zµ0(X, β0)] /e,
(13.4)
where o(X, α) = e(X, α)/{1 −e(X, α)}.
Theorem 13.3 Under Assumption 13.1, if either e(X, α)
=
e(X) or
µ0(X, β0) = µ0(X), then µdr
0T = E{Y (0) | Z = 1}.

<!-- p.211 -->
13.3 Inverse propensity score weighting and doubly robust estimation of τT 185
Proof of Theorem 13.3: We have the decomposition
e

˜µdr
0T −E{Y (0) | Z = 1}

=
E [o(X, α)(1 −Z){Y (0) −µ0(X, β0)} + Zµ0(X, β0)] −E{ZY (0)}
=
E [o(X, α)(1 −Z){Y (0) −µ0(X, β0)} −Z{Y (0) −µ0(X, β0)}]
=
E [{o(X, α)(1 −Z) −Z} {Y (0) −µ0(X, β0)}]
=
E
e(X, α) −Z
1 −e(X, α) {Y (0) −µ0(X, β0)}

=
E

E
e(X, α) −Z
1 −e(X, α) | X

× E{Y (0) −µ0(X, β0) | X}

=
E
e(X, α) −e(X)
1 −e(X, α)
× {µ0(X) −µ0(X, β0)}

.
Therefore, ˜µdr
0T−E{Y (0) | Z = 1} = 0 if either e(X, α) = e(X) or µ0(X, β0) =
µ0(X).
□
Based on the population versions of ˜µdr
0T in (13.4), we can obtain its sample
version to construct a doubly robust estimator for τT.
Definition 13.1 (doubly robust estimator for τT) Based on the data
(Xi, Zi, Yi)n
i=1, we can obtain a doubly robust estimator for τT by the following
steps:
1.obtain the fitted values of the propensity scores e(Xi, ˆα) and
then obtain the fitted values of the odds o(Xi, ˆα) = e(Xi, ˆα)/(1 −
e(Xi, ˆα));
2.obtain the fitted values of the outcome mean under control
µ0(Xi, ˆβ0);
3.construct the doubly robust estimator: ˆτ dr
T = ˆ¯Y (1) −ˆµdr
0T, where
ˆµdr
0T = 1
n1
n
X
i=1
h
o(Xi, ˆα)(1 −Zi){Yi −µ0(Xi, ˆβ0)} + Ziµ0(Xi, ˆβ0)
i
.
By Definition 13.1, we can rewrite ˆτ dr
T as
e(Xi, ˆα) = ˆτ reg
T
−1
n1
n
X
i=1
o(Xi, ˆα)(1 −Zi){Yi −µ0(Xi, ˆβ0)}
or
e(Xi, ˆα) = ˆτ ht
T −1
n1
n
X
i=1
{o(Xi, ˆα)(1 −Zi) + Zi}µ0(Xi, ˆβ0).
Similar to the discussion of ˆτ dr, we can estimate the variance of ˆτ dr
T via the
bootstrap by resampling from (Zi, Xi, Yi)n
i=1. Hahn (1998), Mercatanti and
Li (2014), Shinozaki and Matsuyama (2015) and Yang and Ding (2018b) are
references on the estimation of τT.

<!-- p.212 -->
18613 The Average Causal Effect on the Treated Units and Other Estimands
13.3
An example
The following R function implements two outcome regression estimators, two
IPW estimators, and the doubly robust estimator for τT. To avoid extreme
estimated propensity scores, we can also truncate them from the above.
ATT.est = function(z, y, x, out.family = gaussian , Utruncps = 1)
{
## sample
size
nn
= length(z)
nn1 = sum(z)
## fitted
propensity
score
pscore
= glm(z ~ x, family = binomial)$fitted.values
pscore
= pmin(Utruncps , pscore)
odds
= pscore/(1 - pscore)
## fitted
potential
outcomes
outcome0 = glm(y ~ x, weights = (1 - z),
family = out.family)$fitted.values
## outcome
regression
estimator
ace.reg0 = lm(y ~ z + x)$coef [2]
ace.reg
= mean(y[z==1]) - mean(outcome0[z==1])
## propensity
score
weighting
estimator
ace.ipw0 = mean(y[z==1]) -
mean(odds*(1 - z)*y)*nn/nn1
ace.ipw
= mean(y[z==1]) -
mean(odds*(1 - z)*y)/mean(odds*(1 - z))
## doubly
robust
estimator
res0
= y - outcome0
ace.dr
= ace.reg - mean(odds*(1 - z)*res0)*nn/nn1
return(c(ace.reg0 , ace.reg , ace.ipw0 , ace.ipw , ace.dr))
}
The following R function further implements the bootstrap variance esti-
mators.
OS_ATT = function(z, y, x, n.boot = 10^2 ,
out.family = gaussian , Utruncps = 1)
{
point.est
= ATT.est(z, y, x, out.family , Utruncps)
## nonparametric
bootstrap
n
= length(z)
x
= as.matrix(x)
boot.est
= replicate(n.boot , {
id.boot = sample (1:n, n, replace = TRUE)
