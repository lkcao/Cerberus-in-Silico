# VI Causal Mechanisms with Post-Treatment Variables > Time-Varying Treatment and Confounding > Homework problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 424-431. Cite as [Ding/192_homework_problems.md p.N].

<!-- p.424 -->
398
29 Time-Varying Treatment and Confounding
Proof of Theorem 29.2: Use the tower property by conditioning on
(Z2, Z1, X1, X0) and Lemma 29.1 to obtain
E [h2(Z1, X1, X0){Z2 −e(1, Z1, X1, X0)}E{U2(β) | Z2, Z1, X1, X0}]
=
E [h2(Z1, X1, X0){Z2 −e(1, Z1, X1, X0)}E{U2(β) | Z1, X1, X0}] .
Use the tower property by conditioning on (Z1, X1, X0) to show that the last
identity equals 0 because E{Z2 −e(1, Z1, X1, X0) | Z1, X1, X0} = 0.
Similarly, use the tower property by conditioning on (Z1, X0) and Lemma
29.1 to obtain
E [h1(X0){Z1 −e(1, X0)}E{U1(β) | Z1, X0}]
=
E [h1(X0){Z1 −e(1, X0)}E{U1(β) | X0}] .
Use the tower property by conditioning on X0 to show that the last identity
equals 0 because E{Z1 −e(1, X0) | X0} = 0.
□
To use Theorem 29.4, we must specify h1 and h2 to ensure that there are
enough equations for solving β. Example 29.4 below revisits Example 29.2.
Example 29.4 Under Example 29.2, we can choose h1 = 1 and h2 = (1, Z1)
to obtain
E [{Z2 −e(1, Z1, X1, X0)}{Y −(β2 + β3Z1)Z2}]
=
0,
E [Z1{Z2 −e(1, Z1, X1, X0)}{Y −(β2 + β3Z1)Z2}]
=
0,
E [{Z1 −e(1, X0)}{Y −(β2 + β3Z1)Z2 −β1Z1}]
=
0.
We can then solve for the β’s from the above linear equations; see Problem
29.6. A natural question is whether alternative choices of (h1, h2) can lead
to more efficient estimators. The answer is yes. For example, we can choose
many (h1, h2) and use the generalized method of moment (Hansen, 1982). The
technical details are beyond this book.
Naimi et al. (2017) and Vansteelandt and Joffe (2014) provided tutorials
on the structural nested models.
29.5
Homework problems
29.1
g-null paradox
Consider the simple causal diagram in Figure 29.4 without pre-treatment co-
variates X0 and without the arrows from (Z1, Z2) to Y . So the effect of (Z1, Z2)
on Y is zero.
Revisit Example 29.1. Show that the expectation E{Y (z1, z2)} does not
depend on (z1, z2) if
β1 = β2 = 0 and β3 = 0

<!-- p.425 -->
29.5 Homework problems
399
Z1
/ X1
/ Z2
Y
U
a
>
FIGURE 29.4: With unmeasured confounding between X1 and Y . The causal
diagram ignores the pre-treatment covariates X0.
or
β1 = β2 = 0 and E{X1(z1)} does not depend on z1.
holds.
Remark: However, β3 = 0 in the first condition rules out the dependence
of Y on X1, contradicting the existence of unmeasured confounder U between
X1 and Y ; the independence of E{X1(z1)} on z1 rules out the dependence of
X1 on Z1, contradicting with the existence of the arrow from Z1 on X1. That
is, if there is an unmeasured confounder U between X1 and Y and there is an
arrow from Z1 on X1, then the formula of E{Y (z1, z2)} in Example 29.1 must
depend on (z1, z2), which leads to a contradiction with the absence of arrows
from (Z1, Z2) to Y .
29.2
Recursive estimation under the null model
Consider the recursive estimation method in 29.2.2 under the causal diagram
in Problem 29.1. Show that based on linear models, the estimator converges
to 0.
29.3
IPW under MSM
Prove Theorem 29.3.
29.4
A nonlinear example of Definition 29.2
Another leading example of Definition 29.2 is
logit [pr{Y (z1, z2) = 1 | X0}] = β0 + β1z1 + β2z2 + βT
3X0.
(29.13)
If we observe all potential outcomes, we can solve β by minimizing the expec-
tation of the negative log-likelihood function (see Chapter B.6.2 for a simpler
version):
β = arg min
b
X
z2
X
z1
E

log(1 + eℓ) −Y (z1, z2)ℓ
	
(29.14)
where ℓ= β0+β1z1+β2z2+βT
3X0. Under sequential ignorability, we can solve
β from the following minimization problem that only involves observables.

<!-- p.426 -->
400
29 Time-Varying Treatment and Confounding
Theorem 29.5 (IPW under MSM) Under Assumption 29.1 and Defini-
tion 29.2, the β in (29.14) equals
β = arg min
b
X
z2
X
z1
E

1(Z1 = z1)1(Z2 = z2)
e(z1, X0)e(z2, Z1, X1, X0)

log(1 + eℓ) −Y (z1, z2)ℓ
	
.
Prove Theorem 29.5.
Remark: Theorem 29.5 implies a simple estimation strategy based on
weighted regressions. For instance, under (29.13), we can fit weighted logistic
regression of Yi on (1, Z1i, Z2i, X0i) with weights ˆe−1
1 (Z1i, X0i)ˆe−1
2i (Z2i, Zi1, X1i, X0i).
29.5
Structural nested model with a single time point
Recall the standard setting of observational studies with IID data drawn from
{X, Z, Y (1), Y (0)}. Define the propensity score as e(X) = pr(Z = 1 | X).
Assume
Z
Y (0) | X
and the following structural nested model.
Definition 29.4 (structural nested model with a single time point) The
conditional mean of the individual effect is
E{Y (z) −Y (0) | Z = z, X} = g(z, X; β).
In Definition 29.4, a logical restriction is g(0, X; β) = 0. Prove the following
results.
1.
We have
E{Y −g(Z, X; β) | X, Z} = E{Y −g(Z, X; β) | X} = E{Y (0) | X}.
2.
We have
E
h
h(X){Z −e(X)}{Y −g(Z, X; β)}
i
= 0
(29.15)
for any function h, provided that the moment exists.
Remark: Equation (29.15) is the basis for parameter estimation. Consider
a special case of Definition 29.4 with g(z, X; β) = βz. Choose h(X) = 1 to
obtain
E{(Z −e(X))(Y −βZ)} = 0.
Solve for β to obtain
β = E{(Z −e(X))Y }
E{(Z −e(X))Z}.
Therefore, β equals the coefficient of Z in the TSLS of Y on Z with Z −e(X)
being the IV for Z. With some basic calculations, we can also show that
β = cov{Z −e(X), Y }
cov{Z −e(X)} .

<!-- p.427 -->
29.5 Homework problems
401
Therefore, β equals the coefficient of Z −e(X) in the OLS of Y on Z −e(X),
which appeared in Chapter 14.1 before.
Consider another special case of Definition 29.4 with g(z, X; β) = (β0 +
βT
1X)z. Choose h(X) = (1, X) to obtain
E

Z −e(X)
(Z −e(X))X

(Y −β0Z −βT
1XZ)

= 0.
That is, (β0, β1) equal the coefficients in the TSLS of Y on (Z, XZ) with
(Z −e(X), (Z −e(X))X) being the IV for (Z, XZ).
29.6
Estimation under Example 29.4
We can estimate the β’s by solving the empirical version of the estimating
equations in Example 29.4. We first estimate the two propensity scores and
obtain the centered treatment
ˇZ1i = Z1i −ˆe(1, X0i)
at time point 1 and
ˇZ2i = Z2i −ˆe(1, Z1i, X1i, X0i)
at time point 2.
Show that we can estimate β2 and β3 by running TSLS of Yi on
(Z2i, Z1iZ2i) with ( ˇZ2i, Z1i ˇZ2i) as the IV for (Z2i, Z1iZ2i), and then we can
estimate β1 by running TSLS of Yi −(ˆβ2 + ˆβ3Z1i)Z2i on Z1i with ˇZ1i as the
IV for Z1i.
29.7
g-formula with a treatment at multiple time points
Extend the discussion to the setting with K time points. The temporal order-
ing (but not the causal diagram) of the variables is
X0 →Z1 →X1 →Z2 →· · · →XK−1 →ZK.
Introduce the notation Zk = (Z1, . . . , Zk) and Xk = (X0, X1, . . . , Xk) with
lower case zk and xk denoting the corresponding realized values. With k = 0,
we have X0 = X0 and Z0 is empty. Each unit has 2K potential outcomes:
Y (zK) for all z1, . . . , zK = 0, 1.
Assume sequential ignorability below.
Assumption 29.2 (sequential ignorability at multiple time points) We
have
Zk
Y (zK) | (Zk−1, Xk−1)
for all k = 1, . . . , K and all z1, . . . , zK = 0, 1.

<!-- p.428 -->
402
29 Time-Varying Treatment and Confounding
Prove Theorem 29.6 below.
Theorem 29.6 (g-formula with multiple time points) Under Assump-
tion 29.2,
E{Y (zK)} = E

· · · E{E(Y | zK, XK−1) | zK−1, XK−2} · · · | z1, X0

.
Remark: In Theorem 29.6, I use the simplified notation “zk” for “Zk = zk.”
With discrete X, Theorem 29.6 reduces to
E{Y (zK)}
=
X
x0
X
x1
· · ·
X
xK−1
E(Y | zK, xK−1)
·pr(xK−1 | zK−1, xK−2) · · · pr(x1 | z1, x0)pr(x0);
with continuous X, Theorem 29.6 reduces to
E{Y (zK)}
=
Z
E(Y | zK, xK−1)
·f(xK−1 | zK−1, xK−2) · · · f(x1 | z1, x0)f(x0)dxK−1.
29.8
IPW with treatments at multiple time points
Inherit the setting of Problem 29.7. Define the propensity score at K time
points as
e(z1, X0)
=
pr(Z1 = z1 | X0),
...
e(zk, Zk−1, Xk−1)
=
pr(Zk = zk | Zk−1, Xk−1),
...
e(zK, ZK−1, XK−1)
=
pr(ZK = zK | ZK−1, XK−1).
Prove Theorem 29.8 below assuming overlap implicitly.
Theorem 29.7 (IPW with multiple time points) Under Assumption 29.2,
E{Y (zK)} = E

1(Z1 = z1) · · · 1(ZK = zK)Y
e(z1, X0) · · · e(zK, ZK−1, XK−1)

.
Based on Theorem 29.8, construct the Horvitz–Thompson and Hajek es-
timators.
29.9
MSM with treatments at multiple time points
The number of potential outcomes grows exponentially with K. The formulas
in Problems 29.7 and 29.8 are not directly applicable in finite samples. We
can impose the following structural assumptions on the potential outcomes.

<!-- p.429 -->
29.5 Homework problems
403
Definition 29.5 (MSM with multiple time points) Assume
E{Y (zK) | X0} = f(zK, X0; β).
Two leading examples of Definition 29.5 are
E{Y (zK) | X0} = β0 + β1
K
X
k=1
zk + βT
2X0
and
E{Y (zK) | X0} = β0 +
K
X
k=1
βkzk + βT
K+1X0.
If we know all the potential outcomes, we can solve β from the following
minimization problem:
β = arg min
b
X
zK
E{Y (zK) −f(zK, X0; β)}2.
Theorem 29.8 below shows that under Assumption 29.2, we can solve β from
a minimization problem that only involves observables.
Theorem 29.8 (IPW for MSM with multiple time points) Under As-
sumption 29.2,
β = arg min
b
X
zK
E

1(Z1 = z1) · · · 1(ZK = zK)
e(z1, X0) · · · e(zK, ZK−1, XK−1){Y −f(zK, X0; β)}2

.
29.10
Structural nested model with treatments at multiple time points
Inherit the setting from Problem 29.7 and the notation from Problem 29.8.
This problem presents a general structural nested model.
Definition 29.6 (structural nested model with multiple time points)
The conditional effect at time k is
E{Y (zk, 0) −Y (zk−1, 0) | zk, Xk−1} = gk(zk, Xk−1; β)
for all zk and all k = 1, . . . , K.
In Definition 29.6, a logical restriction is
gk(0, zk−1, Xk−1; β) = 0
for all zk−1 and all k = 1, . . . , K.
Define
Uk(β) = Y −
k
X
s=1
gs(Zs, Xs−1; β)
for all k = 1, . . . , K. Theorem 29.9 below extends Theorem 29.4.

<!-- p.430 -->
404
29 Time-Varying Treatment and Confounding
Theorem 29.9 Under Assumption 29.2 and Definition 29.6, we have
E

hk(Zk−1, Xk−1){Zk −e(1, Zk−1, Xk−1)}Uk(β)

= 0
for any functions hk (k = 1, . . . , K), provided that the moment exists.
Remark: Choosing appropriate hk’s, we can estimate β by solving the
empirical version of Theorem 29.9.
29.11
Recommended reading
Robins et al. (2000) reviewed the MSM. Naimi et al. (2017) reviewed the
g-methods.

<!-- p.431 -->
Part VII
Appendices
