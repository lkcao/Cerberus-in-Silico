# VI Causal Mechanisms with Post-Treatment Variables > Mediation Analysis: Natural Direct and Indirect Effects > The Mediation Formula

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 396-400. Cite as [Ding/178_the_mediation_formula.md p.N].

<!-- p.396 -->
370
27
Mediation Analysis: Natural Direct and Indirect Effects
27.3
The Mediation Formula
Pearl (2001)’s mediation formula relies on the following four assumptions. The
first three essentially assume that the treatment and the mediator are both
randomized conditional on observed covariates.
Assumption 27.2 There is no treatment-outcome confounding:
Z
Y (z, m) | X
for all z and m.
Assumption 27.3 There is no mediator-outcome confounding:
M
Y (z, m) | (X, Z)
for all z and m.
Assumptions 27.2 and 27.3 together are often called sequential ignorability.
They are equivalent to the assumption that (Z, M) are jointly randomized
conditioning on X:
(Z, M)
Y (z, m) | X
(27.1)
for all z and m. I leave the proof of (27.1) as Problem 27.2.
Assumption 27.4 There is no treatment-mediator confounding:
Z
M(z) | X
for all z.
The last assumption is the cross-world independence.
Assumption 27.5 There is no cross-world independence between the poten-
tial outcomes and potential mediators:
Y (z, m)
M(z′) | X
for all z, z′ and m.
Assumptions 27.2–27.4 are very strong, but at least they hold under exper-
iments with randomized treatment and mediator. Assumption 27.5 is stronger
because no physical experiment can ensure it. Because we can never observe
Y (z, m) and M(z′) in any experiment if z ̸= z′, Assumption 27.5 can never
be validated so it is fundamentally metaphysical.
I give an example below in which Assumptions 27.2–27.5 all hold.

<!-- p.397 -->
27.3 The Mediation Formula
371
Example 27.4 Given X, we generate
Z
=
1{gZ(X, εZ) ≥0},
M(z)
=
1{gM(X, z, εM) ≥0},
Y (z, m)
=
gY (X, z, m, εY ),
for z, m = 0, 1, where εZ, εM, εY are all independent random errors. Conse-
quently, we generate the observed values of M and Y from
M
=
M(Z) = 1{gM(X, Z, εM) ≥0},
Y
=
Y (Z, M) = gY (X, Z, M, εY ).
We can verify that Assumptions 27.2–27.5 hold under this data-generating
process. On the contrary, if we allow εM and εY to be εM(z) and εY (z, m),
then Assumptions 27.2–27.5 can fail. See Problem 27.3 for more details.
Pearl (2001) proved the following key result for mediation analysis.
Theorem 27.1 Under Assumptions 27.2–27.5, we have
E{Y (z, Mz′) | X = x} =
X
m
E(Y | Z = z, M = m, X = x)pr(M = m | Z = z′, X = x)
and therefore,
E{Y (z, Mz′)}
=
X
x
E{Y (z, Mz′) | X = x}pr(X = x)
=
X
x
X
m
E(Y | Z = z, M = m, X = x)pr(M = m | Z = z′, X = x)pr(X = x).
Theorem 27.1 assumes that both M and X are discrete. With general M
and X, the mediation formulas become
E{Y (z, Mz′) | X = x} =
Z
E(Y | Z = z, M = m, X = x)f(m | Z = z′, X = x)dm
and
E{Y (z, Mz′)}
=
Z
E{Y (z, Mz′) | X = x}f(x)dx
=
Z Z
E(Y | Z = z, M = m, X = x)f(m | Z = z′, X = x)f(x)dmdx.
From Theorem 27.1, the identification formulas for the means of the nested
potential outcomes depend on the conditional mean of the outcome given the

<!-- p.398 -->
372
27
Mediation Analysis: Natural Direct and Indirect Effects
treatment, mediator, and covariates, as well as the conditional mean of the
mediator given the treatment and covariates. We need to evaluate these two
conditional means at different treatment levels if the nested potential outcome
involves cross-world interventions.
If we drop the cross-world independence assumption, we can modify the
definition of the natural direct and indirect effects and the same formulas hold.
See Problem 27.11 for more details.
I give the proof below.
Proof
of
Theorem
27.1: By the tower property, E{Y (z, Mz′)}
=
E[E{Y (z, Mz′) | X}], so we need only to prove the formula for E{Y (z, Mz′) |
X = x}. Starting with the law of total probability, we have
E{Y (z, Mz′) | X = x}
=
X
m
E{Y (z, Mz′) | Mz′ = m, X = x}pr(Mz′ = m | X = x)
=
X
m
E{Y (z, m) | Mz′ = m, X = x}pr(Mz′ = m | X = x)
=
X
m
E{Y (z, m) | X = x}
|
{z
}
Assumption 27.5
pr(M = m | Z = z′, X = x)
|
{z
}
Assumption 27.4
=
X
m
E(Y | Z = z, M = m, X = x)
|
{z
}
Assumptions 27.2 and 27.3
pr(M = m | Z = z′, X = x).
□
The above proof is trivial from a mathematical perspective. It illustrates
the necessity of Assumptions 27.2–27.5.
Conditional on X = x, the mediation formulas for Y (1, M1) and Y (0, M0)
simplify to
E{Y (1, M1) | X = x}
=
X
m
E(Y | Z = 1, M = m, X = x)pr(M = m | Z = 1, X = x)
=
E(Y | Z = 1, X = x)
and
E{Y (0, M0) | X = x}
=
X
m
E(Y | Z = 0, M = m, X = x)pr(M = m | Z = 0, X = x)
=
E(Y | Z = 0, X = x)
based on the law of total probability; the mediation formula for Y (1, M0)
simplifies to
E{Y (1, M0) | X = x}
=
X
m
E(Y | Z = 1, M = m, X = x)pr(M = m | Z = 0, X = x),

<!-- p.399 -->
27.4 The Mediation Formula
373
where the conditional expectation of the outcome is given Z = 1 but the
conditional distribution of the mediator is given Z = 0. This leads to the
identification formulas of the natural direct and indirect effects.
Corollary 27.1 Under Assumptions 27.2–27.5, the conditional natural direct
and indirect effects are identified by
nde(x)
=
E{Y (1, M0) −Y (0, M0) | X = x}
=
X
m
{E(Y | Z = 1, M = m, X = x) −E(Y | Z = 0, M = m, X = x)}
×pr(M = m | Z = 0, X = x)
and
nie(x)
=
E{Y (1, M1) −Y (1, M0) | X = x}
=
X
m
E(Y | Z = 1, M = m, X = x)
×{pr(M = m | Z = 1, X = x) −pr(M = m | Z = 0, X = x)};
the unconditional ones can be identified by nde = P
x nde(x)pr(X = x) and
nie = P
x nie(x)pr(X = x).
As a special case, with a binary M, the formula of the nie reduces to a
product form below.
Corollary 27.2 Under Assumptions 27.2–27.5, for a binary mediator M, we
have
nie(x) = τZ→M(x)τM→Y (1, x)
and nie = E{nie(X)}, where
τZ→M(x) = pr(M = 1 | Z = 1, X = x) −pr(M = 1 | Z = 0, X = x).
and
τM→Y (z, x) = E(Y | Z = z, M = 1, X = x) −E(Y | Z = z, M = 0, X = x)
I leave the proof of Corollary 27.2 as Problem 27.6. Corollary 27.2 gives
a simple formula in the case of a binary M. With randomized Z conditional
on X, we can view τZ→M(x) as the conditional average causal effect of Z
on M. With randomized M conditional on (X, Z), we can view τM→Y (z, x)
as the conditional average causal effect of M on Y . The conditional natural
indirect effect equals their product. This is coherent with our intuition that
the indirect effect acts from Z to M and then from M to Y .

<!-- p.400 -->
374
27
Mediation Analysis: Natural Direct and Indirect Effects
27.4
The Mediation Formula Under Linear Models
Theorem 27.1 gives the nonparametric identification formula for mediation
analysis. It allows us to derive various formulas for mediation analysis under
different models. I will introduce the famous Baron–Kenny method under lin-
ear models below. VanderWeele (2015) gives explicit formulas for the natural
direct and indirect effects for many commonly used models. I relegate the
details of other models to Section 27.6.
27.4.1
The Baron–Kenny Method
X

β2

θ4

Z
β1
/
θ1
=
M
θ2
/ Y
indirect effect: β1θ2
direct effect: θ1
FIGURE 27.3: The Baron–Kenny method for mediation under linear models
The Baron–Kenny method assumes the following linear models for the
mediator and outcome given the treatment and covariates.
Assumption 27.6 (linear models for the Baron–Kenny method) Both
the mediator and outcome follow linear models:

E(M | Z, X)
=
β0 + β1Z + βT
2X,
E(Y | Z, M, X)
=
θ0 + θ1Z + θ2M + θT
4X.
Under these linear models, the formulas for the natural direct and indirect
effects simplify to functions of the coefficients.
Corollary 27.3 (Baron–Kenny formulas for mediation) Under Assump-
tions 27.2–27.5 and 27.6, we have
nde = θ1,
nie = θ2β1.
The formulas in Corollary 27.3 are intuitive based on Figure 27.3. The
