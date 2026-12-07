# VI Causal Mechanisms with Post-Treatment Variables > Controlled Direct Effect > Discussion

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 409-410. Cite as [Ding/185_discussion.md p.N].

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

<!-- p.410 -->
384
28 Controlled Direct Effect
TABLE 28.1: Causal frameworks for intermediate variables
chapter
framework
direct effect
indirect effect
26
principal stratification
τ(1, 1), τ(0, 0)
?
27
mediation analysis
nde
nie
28
controlled direct effect
cde(m)
?
and cross-world independence. The principal stratification and controlled di-
rect effect frameworks cannot define indirect effects but they do not involve
nested potential outcomes and cross-world independence. Moreover, the prin-
cipal stratification framework does not necessarily require that M lies on the
causal pathway from the treatment to the outcome. However, its identifica-
tion and estimation involves disentangling mixture distributions, which is a
nontrivial task in statistics.
28.4
Homework problems
28.1
cde and nde
Show that under cross-world independence Y (z, m)
M(z′) | X for all z, z′
and m, the conditional controlled direct effect cde(m | x) = E{Y (1, m) −
Y (0, m) | X = x} and the conditional natural direct effect nde(x) =
E{Y (1, M0) −Y (0, M0) | X = x} have the following relationship:
nde(x) =
X
m
cde(m | x)pr(M0 = m | X = x)
for a discrete M. Without the cross-world independence, does this relationship
still hold in general?
28.2
Observational studies with a multi-valued treatment
Theorem 28.1 is a special case of the following theorem for unconfounded
observational studies with multiple treatment levels (Imai and Van Dyk, 2004;
Cattaneo, 2010). Below, I state the general problem and theorem.
Consider an observational study with a multi-valued treatment Z ∈
{1, . . . , K}, covariates X, and outcome Y . Unit i has K potential outcomes
Yi(1), . . . , Yi(K) corresponding to the K treatment levels. In general, we can
define causal effect in terms of contrasts of the potential outcomes:
τC =
K
X
k=1
CkE{Y (k)}
