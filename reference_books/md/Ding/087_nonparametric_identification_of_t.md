# III Observational studies > The Average Causal Effect on the Treated Units and Other Estimands > Nonparametric identification of T

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 207-209. Cite as [Ding/087_nonparametric_identification_of_t.md p.N].

<!-- p.207 -->
13
The Average Causal Effect on the Treated
Units and Other Estimands
Chapters 10–12 focused on the identification and estimation of the average
causal effect τ = E{Y (1) −Y (0)} under the ignorability and overlap as-
sumptions. Conceptually, it is straightforward to extend the discussion to the
average causal effects on the treated and control units:
τT
=
E{Y (1) −Y (0) | Z = 1},
τC
=
E{Y (1) −Y (0) | Z = 0}.
If τT and τC differ from τ, then the average causal effects are heterogeneous
across the treatment and control groups. Whether we should estimate τT, τC
or τ depends on the practical question of interest.
Because of the symmetry, this chapter focuses on τT. Chapter 13.4 also
discusses extensions to other estimands.
13.1
Nonparametric identification of τT
The average causal effect on the treated units equals
τT = E(Y | Z = 1) −E{Y (0) | Z = 1},
where the first term E(Y | Z = 1) is directly identifiable from the data and
the second term E{Y (0) | Z = 1} is counterfactual. The key assumption to
identify the second term is the following ignorability and overlap assumptions.
Assumption 13.1 Z
Y (0) | X and e(X) < 1.
Because the key is to identify E{Y (0) | Z = 1}, we only need the “one-
sided” ignorability and overlap assumptions. Under Assumption 13.1, we have
the following identification result for τT.
Theorem 13.1 Under Assumption 13.1, we have
E{Y (0) | Z = 1}
=
E {E(Y | Z = 0, X) | Z = 1}
=
Z
E(Y | Z = 0, X = x)f(x | Z = 1)dx.
181

<!-- p.208 -->
18213 The Average Causal Effect on the Treated Units and Other Estimands
By Theorem 13.1 the counterfactual mean E{Y (0) | Z = 1} equals the
conditional mean of the observed outcomes under the control, averaged over
the distribution of the covariates under the treatment. It implies that τT is
nonparametrically identified by
τT = E(Y | Z = 1) −E {E(Y | Z = 0, X) | Z = 1}
(13.1)
Proof of Theorem 13.1: We have
E{Y (0) | Z = 1}
=
E

E{Y (0) | Z = 1, X} | Z = 1

=
E

E{Y (0) | Z = 0, X} | Z = 1

=
E {E(Y | Z = 0, X) | Z = 1}
=
Z
E(Y | Z = 0, X = x)f(x | Z = 1)dx.
□
With a discrete X, the identification formula in Theorem 13.1 reduces to
E{Y (0) | Z = 1} =
K
X
k=1
E(Y | Z = 0, X = k)pr(X = k | Z = 1),
motivating the following stratified estimator for τT:
ˆτT = ˆ¯Y (1) −
K
X
k=1
ˆπ[k]|1 ˆ¯Y[k](0),
where ˆπ[k]|1 = n[k]1/n1 is the proportion of category k of X among the treated
units.
For continuous X, we need to fit an outcome model for E(Y | Z = 0, X)
using the control units. If the fitted values for the control potential outcomes
are ˆµ0(Xi), then the outcome regression estimator is
ˆτ reg
T
= ˆ¯Y (1) −n−1
1
n
X
i=1
Ziˆµ0(Xi) = n−1
1
n
X
i=1
Zi{Yi −ˆµ0(Xi)}.
Example 13.1 If we specify a linear model for all units
E(Y | Z, X) = β0 + βzZ + βT
xX,
then
τT
=
E{E(Y | Z = 1, X) −E(Y | Z = 0, X) | Z = 1}
=
βz.
If we run OLS to obtain (ˆβ0, ˆβz, ˆβx), then we can use ˆβz to estimate τT.
Section 10.4.2 shows that ˆβz is an estimator for τ, and this example further
shows that ˆβz is an estimator for τT. This is not surprising because the linear
model assumes constant causal effects across units.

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
