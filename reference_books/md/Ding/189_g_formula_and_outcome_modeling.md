# VI Causal Mechanisms with Post-Treatment Variables > Time-Varying Treatment and Confounding > g-formula and outcome modeling

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 415-419. Cite as [Ding/189_g_formula_and_outcome_modeling.md p.N].

<!-- p.415 -->
29.2 g-formula and outcome modeling
389
Z1
/
&
$
X1
'
/ Z2
/ Y
U
a
>
FIGURE 29.2: Assumption 29.1 holds with unmeasured confounding between
X1 and Y . The causal diagram conditions on the pre-treatment covariates X0.
29.2
g-formula and outcome modeling
Recall the outcome-based identification formula with a treatment at a single
time point:
E{Y (z)} = E{E(Y | Z = z, X)}.
With discrete X, it reduces to
E{Y (z)} =
X
x
E(Y | Z = z, X = x)pr(X = x);
with continuous X, it reduces to
E{Y (z)} =
Z
E(Y | Z = z, X = x)f(x)dx.
The following result extends it to the setting with treatments at two time
points.
Theorem 29.1 Under Assumption 29.1,
E{Y (z1, z2)} = E
h
E{E(Y | z2, z1, X1, X0) | z1, X0}
i
.
(29.1)
In Theorem 29.1, I simplify the notation ‘Z2 = z2” to “z2”. To void com-
plex formulas in this chapter, I will use the lowercase letter to represent the
event that the random variable takes the corresponding value. With discrete
X0 and X1, the identification formula (29.1) reduces to
E{Y (z1, z2)} =
X
x0
X
x1
E(Y | z2, z1, x1, x0)pr(x1 | z1, x0)pr(x0);
(29.2)
with continuous X0 and X1, the identification formula (29.1) reduces to
E{Y (z1, z2)} =
Z Z
E(Y | z2, z1, x1, x0)f(x1 | z1, x0)f(x0)dx1dx0.
(29.3)

<!-- p.416 -->
390
29 Time-Varying Treatment and Confounding
Compare (29.2) with the formula based on the law of total probability to gain
more insights:
E(Y )
=
X
x0
X
z1
X
x1
X
z2
E(Y | z2, z1, x1, x0)
pr(z2 | z1, x1, x0)pr(x1 | z1, x0)pr(z1 | x0)pr(x0). (29.4)
Erasing the probabilities of Z2 and Z1 in (29.4), we can obtain the formula
(29.3). This is intuitive because the potential outcome Y (z1, z2) has the mean-
ing of fixing Z1 and Z2 at z1 and z2, respectively.
Robins called (29.2) and (29.3) the g-formulas. Now I will prove Theorem
29.1.
Proof of Theorem 29.1: By the tower property,
E{Y (z1, z2)} = E
h
E{Y (z1, z2) | X0}
i
,
so I will focus on E{Y (z1, z2) | X0}. By Assumption 29.1(1) and the tower
property,
E{Y (z1, z2) | X0}
=
E{Y (z1, z2) | z1, X0}
=
E
h
E{Y (z1, z2) | z1, X1, X0} | z1, X0
i
.
By Assumption 29.1(2),
E{Y (z1, z2) | X0}
=
E
h
E{Y (z1, z2) | z2, z1, X1, X0} | z1, X0
i
=
E
h
E{Y | z2, z1, X1, X0} | z1, X0
i
.
The formula (29.1) follows.
□
29.2.1
Plug-in estimation based on outcome modeling
The g-formulas (29.2) and (29.3) suggest that to estimate the means of the
potential outcomes, we need to model E(Y | z2, z1, x1, x0), pr(x1 | z1, x0) and
pr(x0). With these fitted models, we can plug them into the g-formulas.
With some special functional forms, this task can be simplified. Example
29.1 below gives the results under a linear model for the outcome.
Example 29.1 Assume a linear outcome model
E(Y | z2, z1, x1, x0) = β0 + β1z2 + β2z1 + β3x1 + β4x0.
We can verify that
E{Y (z1, z2)}
=
X
x0
X
x1
(β0 + β1z2 + β2z1 + β3x1 + β4x0)pr(x1 | z1, x0)pr(x0)
=
β0 + β1z2 + β2z1 + β3
X
x0
E(X1 | z1, x0)pr(x0) + β4E(X0).

<!-- p.417 -->
29.2 g-formula and outcome modeling
391
Define
E{X1(z1)} =
X
x0
E(X1 | z1, x0)pr(x0)
(29.5)
to simplify the formula as
E{Y (z1, z2)} = β0 + β1z2 + β2z1 + β3E{X1(z1)} + β4E(X0).
In (29.5), I introduce the potential outcome of X1 under the treatment Z1 = z1
at time point 1. It is reasonable because the right-hand side of (29.5) is the
identification formula of E{X1(z1)} under ignorability X1(z1)
Z1 | X0 for
z1 = 0, 1. We do not really need the potential outcome X1(z1) and the ignor-
ability, but it is a convenient notation and matches our previous discussion.
Define τZ1→X1 = E{X1(1) −X1(0)}. We can verify that
E{Y (1, 0) −Y (0, 0)}
=
β2 + β3τZ1→X1,
E{Y (0, 1) −Y (0, 0)}
=
β1,
E{Y (1, 1) −Y (0, 0)}
=
β1 + β2 + β3τZ1→X1.
Therefore, we can estimate the effect of (Z1, Z2) on Y based on the above for-
mulas by first estimating the regression coefficients βs and the average causal
effect of Z1 on X1 using standard methods.
If we further assume a linear model for X1
E(X1 | Z1, X0) = γ0 + γ1z1 + γ2x0,
then τZ1→X1 = γ1 and
E{Y (1, 0) −Y (0, 0)}
=
β2 + β3γ1,
(29.6)
E{Y (0, 1) −Y (0, 0)}
=
β1,
(29.7)
E{Y (1, 1) −Y (0, 0)}
=
β1 + β2 + β3γ1.
(29.8)
The formulas in (29.6)–(29.8) are intuitive based on Figure 29.3 with regres-
sion coefficients on the arrows. In (29.6), the effect of Z1 equals the sum of
the coefficients on the paths Z1 →Y and Z1 →X1 →Y ; in (29.7), the effect
of Z2 equals the coefficient on the path Z2 →Y ; in (29.8), the total effect of
(Z1, Z2) equals the sum of the coefficients on the paths Z1 →Y , Z1 →X1 →Y
and Z2 →Y .
However, Robins and Wasserman (1997) pointed out a surprising drawback
of the plug-in estimation based on outcome modeling. They showed that with
model misspecification in this strategy, data analyzers may falsely reject the
null hypothesis of zero causal effect of (Z1, Z2) on Y even when the true
effect is zero in the data-generating process. They called it the g-null paradox.
Perhaps surprisingly, they show that the g-null paradox may even arise in the
simple linear outcome model in Example 29.1. McGrath et al. (2021) revisited
this paradox. See Problem 29.1 for more details.

<!-- p.418 -->
392
29 Time-Varying Treatment and Confounding
Z1
γ1
/
&
β2
$
X1
β3
'
/ Z2
β1
/ Y
FIGURE 29.3: A linear causal diagram with coefficients on the arrows, con-
ditional on the pre-treatment covariates X0.
29.2.2
Recursive estimation based on outcome modeling
The plug-in estimation in Section 29.2.1 involves modeling the time-varying
confounder X1 and causes the unpleasant g-null paradox. It is not a desirable
method.
Recall the outcome regression estimator with a treatment at a single time
based on E{Y (z)} = E{E(Y | Z = z, X)}. We first fit a model of Y on X
using the subset of the data with Z = z, and obtain the fitted values ˆYi(z) for
all units. We then obtain the estimator
ˆE{Y (z)} = n−1
n
X
i=1
ˆYi(z).
Similarly, the recursive expectation formula in (29.1) motivates a simpler
method for estimation. Start from the inner conditional expectation, denoted
by
˜Y2(z1, z2) = E(Y | Z2 = z2, Z1 = z1, X1, X0).
We can fit a model of Y on (X1, X0) using the subset of the data with (Z2 =
z2, Z1 = z1), and obtain the fitted values ˆY2i(z1, z2) for all units. Move on to
outer conditional expectation, denoted by
˜Y1(z1, z2) = E{ ˜Y2(z1, z2) | Z1 = z1, X0}.
We can fit a model of ˆY2(z1, z2) on X0 using the subset of data with Z1 = z1,
and obtain the fitted values ˆY1i(z1, z2) for all units. The final estimator for
E{Y (z1, z2)} is then
ˆE{Y (z1, z2)} = n−1
n
X
i=1
ˆY1i(z1, z2).
The above recursive estimation does not involve fitting a model for X1 and
avoids the g-null paradox. See Problem 29.2 for a special case. However, the
estimator based on recursive regression is not easy to implement because it
involves modeling variables that do not correspond to the natural structure
of the causal diagram, e.g., ˜Y2(z1, z2).

<!-- p.419 -->
29.3 Inverse propensity score weighting
393
29.3
Inverse propensity score weighting
Recall the IPW identification formula with a treatment at a single time point:
E{Y (z)} = E

1(Z = z)Y
pr(Z = z | X)

.
The following result extends it to the setting with a treatment at two time
points. Define
e(z1, X0) = pr(Z1 = z1 | X0)
and
e(z2, Z1, X1, X0) = pr(Z2 = z2 | Z1, X1, X0)
as the propensity scores at time points 1 and 2, respectively.
Theorem 29.2 Under Assumption 29.1,
E{Y (z1, z2)} = E
 1(Z1 = z1)1(Z2 = z2)Y
e(z1, X0)e(z2, Z1, X1, X0)

.
(29.9)
Theorem 29.2 reveals the omitted overlap assumption:
0 < e(z1, X0) < 1,
0 < e(z2, Z1, X1, X0) < 1
for all z1 and z2. If some propensity scores are 0 or 1, then the identification
formula (29.9) blows up to infinity.
Proof of Theorem 29.2: Conditioning on (Z1, X1, X0) and using Assump-
tion 29.1(2), we can simplify the right-hand side of (29.9) as
E

1(Z1 = z1)1(Z2 = z2)Y (z1, z2)
pr(Z1 = z1 | X0)pr(Z2 = z2 | Z1, X1, X0)

=
E
1(Z1 = z1)pr(Z2 = z2 | Z1, X1, X0)E(Y (z1, z2) | Z1, X1, X0)
pr(Z1 = z1 | X0)pr(Z2 = z2 | Z1, X1, X0)

=
E

1(Z1 = z1)
pr(Z1 = z1 | X0)E(Y (z1, z2) | Z1, X1, X0)

=
E

1(Z1 = z1)
pr(Z1 = z1 | X0)Y (z1, z2)

,
(29.10)
where (29.10) follows from the tower property.
Conditioning on X0 and using Assumption 29.1(1), we can simplify the
right-hand side of (29.10) as
E
pr(Z1 = z1 | X0)
pr(Z1 = z1 | X0)E(Y (z1, z2) | X0)

=
E {E(Y (z1, z2) | X0)}
=
E{Y (z1, z2)},
