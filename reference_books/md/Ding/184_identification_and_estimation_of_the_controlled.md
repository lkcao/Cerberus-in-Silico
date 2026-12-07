# VI Causal Mechanisms with Post-Treatment Variables > Controlled Direct Effect > Identification and estimation of the controlled direct effect

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 407-409. Cite as [Ding/184_identification_and_estimation_of_the_controlled.md p.N].

<!-- p.407 -->
28
Controlled Direct Effect
The formulation of mediation analysis in Chapter 27 relies on the nested po-
tential outcomes, and fundamentally, some nested potential outcomes are not
observable in any physical experiments. If we stick to the Popperian philosophy
of science reviewed in Chapter 27.2.2, we should only define causal parame-
ters in terms of quantities that are observable under some experiments. This
chapter discusses an alternative view of causal inference with an intermediate
variable. In this view, we only define the direct effect but can not define the
indirect effect.
28.1
Definition of the controlled direct effect
We view Z and M as two treatment factors that can be manipulated, and
define potential outcomes Y (z, m) for z = 0, 1 and m ∈M. Based on these
potential outcomes, we can define the controlled direct effect (CDE) below.
Definition 28.1 (CDE) Define
cde(m) = E{Y (1, m) −Y (0, m)}.
By definition, cde(m) is the average causal effect of the treatment if
the intermediate variable is fixed at m. The parameter cde(m) can capture
the direct effect of the treatment holding the mediator at m. However, this
formulation cannot capture the indirect effect. In particular, the parameter
E{Y (z, 1) −Y (z, 0)} only measures the effect of the mediator on the outcome
holding the treatment at z. This is not a meaningful definition of the indirect
effect.
28.2
Identification and estimation of the controlled di-
rect effect
To identify cde(m), we need the following assumption, which requires that Z
and M are jointly randomized given X.
381

<!-- p.408 -->
382
28 Controlled Direct Effect
Assumption 28.1 Sequential ignorability requires
Z
Y (z, m) | X,
M
Y (z, m) | (Z, X)
or, equivalently (see Problem 27.2),
(Z, M)
Y (z, m) | X.
I will focus on the case with a binary Z and M. Mathematically, we can
just view this problem as an observational study with four treatment levels
(z, m) ∈{(0, 0), (0, 1), (1, 0), (1, 1)}.
The following theorem extends the results for observational studies with a
binary treatment, identifying
µzm = E{Y (z, m)}
based on outcome regression, IPW, and doubly robust estimation.
Define
µzm(x) = E(Y | Z = z, M = m, X = x)
as the outcome mean conditional on the treatment, mediator, and covariates.
Define
ezm(x)
=
pr(Z = z, M = m | X = x)
=
pr(Z = z | X = x)pr(M = m | Z = z, X = x)
as the probability of the joint value of Z and M conditional on the covariates.
Theorem 28.1 Under Assumption 28.1, we have
µzm = E{µzm(X)} = E
I(Z = z, M = m)Y
ezm(X)

.
Moreover, based on the working models ezm(X, α) and µzm(X, β) for ezm(X)
and µzm(X), respectively, we have the doubly robust formula
µdr
zm = E{µzm(X, β)} + E
I(Z = z, M = m){Y −µzm(X, β)}
ezm(X, α)

,
which equals µzm if either ezm(X, α) = ezm(X) or µzm(X, β) = µzm(X).
The proof of Theorem 28.1 is similar to those for the standard uncon-
founded observational studies. Problem 28.2 gives a general result. Based on
the outcome mean model, we can obtain ˆµzm(x) for µzm(x). Based on the
treatment model, we can obtain ˆez(x) for pr(Z = z | X = x); based on the

<!-- p.409 -->
28.3 Discussion
383
intermediate variable model, we can obtain ˆem(z, x) for pr(M = m | Z =
z, X = x). We can then estimate µzm by outcome regression
ˆµreg
zm = n−1
n
X
i=1
ˆµzm(Xi),
by IPW
ˆµht
zm
=
n−1
n
X
i=1
I(Zi = z, Mi = m)Yi
ˆez(Xi)ˆem(z, Xi)
,
ˆµhaj
zm
=
n
X
i=1
I(Zi = z, Mi = m)Yi
ˆez(Xi)ˆem(z, Xi)
.
n
X
i=1
I(Zi = z, Mi = m)
ˆez(Xi)ˆem(z, Xi) ,
or by augmented IPW
ˆµdr
zm = ˆµreg
zm + n−1
n
X
i=1
I(Zi = z, Mi = m){Yi −ˆµzm(Xi)}
ˆez(Xi)ˆem(z, Xi)
.
We can then estimate cde(m) by ˆµ∗
1m −ˆµ∗
0m (∗= reg, ht, haj, dr) and use the
bootstrap to approximate the standard error.
If we are willing to assume a linear outcome model, the controlled direct
effect simplifies to the coefficient of the treatment. Example 28.1 below gives
the details.
Example 28.1 Under Assumption 28.1 and a linear outcome model,
E(Y | Z, M, X) = θ0 + θ1Z + θ2M + θT
4X,
we can show that cde(m) equals the coefficient θ1, which coincides with the
natural direct effect in the Baron–Kenny method. I relegate the proof to Prob-
lem 28.3.
28.3
Discussion
The formulation of the controlled direct effect does not involve nested or a
priori counterfactual potential outcomes, and its identification does not re-
quire the cross-world counterfactual independence assumption. The parameter
cde(m) can capture the direct effect of the treatment holding the mediator at
m. However, this formulation cannot capture the indirect effect. I summarize
the causal frameworks for intermediate variables in Table 28.1.
The mediation analysis framework can decompose the total effect into
natural direct and indirect effects, but it requires nested potential outcomes
