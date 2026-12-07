# III Observational studies > The Doubly Robust or the Augmented Inverse Propensity Score Weighting Estimator for the Average Causal Effect > The doubly robust estimator

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 196-198. Cite as [Ding/081_the_doubly_robust_estimator.md p.N].

<!-- p.196 -->
170
12 Doubly Robust Estimator
12.1
The doubly robust estimator
12.1.1
Population version
We posit a model for the conditional means of the outcome µ1(X, β1) and
µ0(X, β0), indexed by the parameters β1 and β0. For example, if the condi-
tional means are linear or logistic under the working model, then the param-
eters are just the regression coefficients. If the outcome model is correctly
specified, then µ1(X, β1) = µ1(X) and µ0(X, β0) = µ0(X). We posit a work-
ing model for the propensity score e(X, α), indexed by the parameter α. For
example, if the working model is logistic, then α is the regression coefficient.
If the propensity score model is correctly specified, then e(X, α) = e(X). In
practice, both models may be misspecified. Sometimes, we call them working
models due to the possibility of misspecification.
Define
˜µdr
1
=
E
Z{Y −µ1(X, β1)}
e(X, α)
+ µ1(X, β1)

,
(12.3)
˜µdr
0
=
E
(1 −Z){Y −µ0(X, β0)}
1 −e(X, α)
+ µ0(X, β0)

,
(12.4)
which can also be written as
˜µdr
1
=
E

ZY
e(X, α) −Z −e(X, α)
e(X, α)
µ1(X, β1)

,
(12.5)
˜µdr
0
=
E
 (1 −Z)Y
1 −e(X, α) −e(X, α) −Z
1 −e(X, α) µ0(X, β0)

.
(12.6)
The formulas in (12.3) and (12.4) augment the outcome regression estima-
tor by inverse propensity score weighting terms of the residuals. The formulas
in (12.5) and (12.6) augment the IPW estimator by the imputed outcomes. For
this reason, the doubly robust estimator is also called the augmented inverse
propensity score weighting (AIPW) estimator.
The augmentation strengthens the theoretical properties in the following
sense.
Theorem 12.1 Assume ignorability Z
{Y (1), Y (0)} | X and overlap 0 <
e(X) < 1.
1. If either e(X, α) = e(X) or µ1(X, β1) = µ1(X), then ˜µdr
1
=
E{Y (1)}.
2. If either e(X, α) = e(X) or µ0(X, β0) = µ0(X), then ˜µdr
0
=
E{Y (0)}.
3. If either e(X, α) = e(X) or {µ1(X, β1) = µ1(X), µ0(X, β0) =
µ0(X)}, then ˜µdr
1 −˜µdr
0 = τ.

<!-- p.197 -->
12.1 The doubly robust estimator
171
By Theorem 12.1, ˜µdr
1 −˜µdr
0 equals τ if either the propensity score model
or the outcome model is correctly specified. That’s why it is called the doubly
robust estimator.
Proof of Theorem 12.1: I only prove the result for µ1 = E{Y (1)}. The
proof for the result for µ0 = E{Y (0)} is similar.
We have the decomposition
˜µdr
1 −E{Y (1)}
=
E
Z{Y (1) −µ1(X, β1)}
e(X, α)
−{Y (1) −µ1(X, β1)}

(by definition)
=
E
Z −e(X, α)
e(X, α)
{Y (1) −µ1(X, β1)}

(combining terms)
=
E

E
Z −e(X, α)
e(X, α)
{Y (1) −µ1(X, β1)} | X

(tower property)
=
E

E
Z −e(X, α)
e(X, α)
| X

× E {Y (1) −µ1(X, β1) | X}

(ignorability)
=
E
e(X) −e(X, α)
e(X, α)
× {µ1(X) −µ1(X, β1)}

.
Therefore, ˜µdr
1 −E{Y (1)} = 0 if either e(X, α) = e(X) or µ1(X, β1) = µ1(X).
□
12.1.2
Sample version
Based on the population versions of ˜µdr
1 and ˜µdr
0 , we can obtain their sample
analogs to construct a doubly robust estimator for τ.
Definition 12.1 (doubly robust estimator for the average causal effect)
Based on the data (Xi, Zi, Yi)n
i=1, we can obtain a doubly robust estimator for
τ by the following steps:1
1.obtain the fitted values of the propensity scores: e(Xi, ˆα);
2.obtain the fitted values of the outcome means: µ1(Xi, ˆβ1) and
µ0(Xi, ˆβ0);
3.construct the doubly robust estimator: ˆτ dr = ˆµdr
1 −ˆµdr
0 , where
ˆµdr
1 = 1
n
n
X
i=1
"
Zi{Yi −µ1(Xi, ˆβ1)}
e(Xi, ˆα)
+ µ1(Xi, ˆβ1)
#
and
ˆµdr
0 = 1
n
n
X
i=1
"
(1 −Zi){Yi −µ0(Xi, ˆβ0)}
1 −e(Xi, ˆα)
+ µ0(Xi, ˆβ0)
#
.
1I used ˆe(Xi) for e(Xi, ˆα) and ˆµz(Xi) for µz(Xi, ˆβ1) before when I did not want to
emphasize the parameters in the working models.

<!-- p.198 -->
172
12 Doubly Robust Estimator
By Definition 12.1, we can also write the doubly robust estimator as
ˆτ dr = ˆτ reg + 1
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
Analogous to (12.5) and (12.6), we can also rewrite it as
ˆτ dr = ˆτ ipw −1
n
n
X
i=1
Zi −e(Xi, ˆα)
e(Xi, ˆα)
µ1(Xi, ˆβ1) + 1
n
n
X
i=1
e(Xi, ˆα) −Zi
1 −e(Xi, ˆα) µ0(Xi, ˆβ0).
Funk et al. (2011) suggested to approximate the variance of ˆτ dr via the
nonparametric bootstrap by resampling from (Zi, Xi, Yi)n
i=1.
12.2
More intuition and theory for the doubly robust
estimator
Although the beginning of this chapter claims that the basic identification
formulas based on outcome regression and IPW immediately yield infinitely
many other identification formulas, the particular forms of the doubly robust
estimators in (12.3) and (12.4) are not obvious to come up with. The original
motivation for (12.3) and (12.4) was quite theoretical, and relied on something
called the semiparametric efficiency theory in advanced mathematical statis-
tics (Bickel et al., 1993). It is beyond the level of this book. Below I will give
two intuitive perspectives to construct (12.3) and (12.4). Both Sections 12.2.1
and 12.2.2 below focus on the estimation of E{Y (1)} since the estimation of
E{Y (0)} is similar by symmetry.
12.2.1
Reducing the variance of the IPW estimator
The IPW estimator for µ1 based on
µ1 = E
 ZY
e(X)

completely ignores the outcome model of Y . It has the advantage of being
consistent without assuming any outcome model. However, if the covariates
are predictive of the outcome, the residual based on a working outcome model
usually has a smaller variance than the outcome even when this working out-
come model is wrong. With a possibly misspecified outcome model µ1(X, β1),
a trivial decomposition holds:
µ1 = E{Y (1)} = E{Y (1) −µ1(X, β1)} + E{µ1(X, β1)}.
