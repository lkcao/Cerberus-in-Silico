# III Observational studies > The Doubly Robust or the Augmented Inverse Propensity Score Weighting Estimator for the Average Causal Effect > More intuition and theory for the doubly robust estimator

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 198-199. Cite as [Ding/082_more_intuition_and_theory_for_the_doubly_robust.md p.N].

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

<!-- p.199 -->
12.3 Examples
173
If we apply the IPW formula to the first term in the above formula viewing
Y (1) −µ1(X, β1) as a “pseudo potential outcome” under the treatment, we
can rewrite the above formula as
µ1
=
E
Z{Y −µ1(X, β1)}
e(X)

+ E{µ1(X, β1)}
(12.7)
=
E
Z{Y −µ1(X, β1)}
e(X)
+ µ1(X, β1)

,
(12.8)
which holds if the propensity score model is correct without assuming that
the outcome model is correct. Using a working model to improve efficiency
is an old idea from survey sampling. Little and An (2004) and Lumley et al.
(2011) pointed out its connection with the doubly robust estimator.
12.2.2
Reducing the bias of the outcome regression estima-
tor
The discussion in Section 12.2.1 starts with the IPW estimator and improves
its efficiency based on a working outcome model. Alternatively, we can also
start with an outcome regression estimator based on
˜µ1 = E{µ1(X, β1)}
which may not be the same as µ1 since the outcome model may be wrong.
The bias of this estimator is E{µ1(X, β1) −Y (1)}, which can be estimated by
an IPW estimator
B = E
Z{µ1(X, β1) −Y }
e(X)

if the propensity score model is correct. So a de-biased estimator is ˜µ1 −B,
which is identical to (12.8).
12.3
Examples
12.3.1
Summary of some canonical estimators for τ
The following R code implements the outcome regression, HT, Hajek, and
doubly robust estimators for τ. These estimators can be conveniently imple-
mented based on the fitted values of the glm function. The default choice for
the propensity score model is the logistic model, and the default choice for the
outcome model is the linear model with out.family = gaussian2. For binary
outcomes, we can also specify out.family = binomial to fit the logistic model.
2The
glm
function
is
more
general
than
the
lm
function.
With
out.family = gaussian, glm is identical to lm.
