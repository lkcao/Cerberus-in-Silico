# VI Causal Mechanisms with Post-Treatment Variables > Time-Varying Treatment and Confounding > Multiple time points

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 420-424. Cite as [Ding/191_multiple_time_points.md p.N].

<!-- p.420 -->
394
29 Time-Varying Treatment and Confounding
where, again, the last line follows from the tower property.
□
The estimator based on IPW is much simpler which only involves modeling
two binary treatment indicators. First, we can fit a model of Z1 on X0 to
obtain the fitted values ˆe1(z1, X0i) and fit a model of Z2 on (Z1, X1, X0) to
obtain the fitted values ˆe2(z2, Z1i, X1i, X0i) for all units. Then, we obtain the
following IPW estimator:
ˆEht{Y (z1, z2)} = n−1
n
X
i=1
1(Z1i = z1)1(Z2i = z2)Yi
ˆe1(z1, X0i)ˆe2(z2, Z1i, X1i, X0i).
Similar to the discussion in Chapter 11, the HT estimator is not in-
variant to the location shift of the outcome and suffers from instability
in finite samples. A modified Hajek-type estimator is ˆEhaj{Y (z1, z2)} =
ˆEht{Y (z1, z2)}/ˆ1ht(z1, z2), where
ˆ1ht(z1, z2) = n−1
n
X
i=1
1(Z1i = z1)1(Z2i = z2)
ˆe1(z1, X0i)ˆe2(z2, Z1i, X1i, X0i).
29.4
Multiple time points
Extending the estimation strategies in Sections 29.2 and 29.3 is not immediate
with multiple time points. Even with a binary treatment and K time points,
the number of treatment combinations grows exponentially with K (for exam-
ple, 25 = 32 and 210 = 1024). Consequently, the outcome regression and IPW
estimators in Sections 29.2 and 29.3 are not feasible in finite samples because
they require enough data for every combination of the treatment levels.
29.4.1
Marginal structural model
A powerful approach is based on the marginal structural model (MSM)
(Robins et al., 2000; Hern´an et al., 2000). For simplicity of notation, I will
only present the MSM with K = 2 although its main use is in the general
case.
Definition 29.1 (MSM) The marginal mean of Y (z1, z2) equals
E{Y (z1, z2)} = f(z1, z2; β).
A leading example of Definition 29.1 is E{Y (z1, z2)} = β0+β1z1+β2z2. It is
also straightforward to include the baseline covariates in the model. Definition
29.2 below extends Definition 29.1.
Definition 29.2 (MSM with baseline covariates) The mean of Y (z1, z2)
conditional on X0 equals
E{Y (z1, z2) | X0} = f(z1, z2, X0; β).

<!-- p.421 -->
29.4 Multiple time points
395
A leading example of Definition 29.2 is
E{Y (z1, z2) | X0} = β0 + β1z1 + β2z2 + βT
3X0.
(29.11)
If we observe all the potential outcomes, we can solve β from the following
minimization problem:
β = arg min
b
X
z2
X
z1
E{Y (z1, z2) −f(z1, z2, X0; b)}2.
(29.12)
For simplicity, I focus on the least squares formulation. We can also extend the
discussion to general models; see Problem 29.4 for an example of the logistic
model.
Under sequential ignorability, we can solve β from the following minimiza-
tion problem that only involves observables.
Theorem 29.3 (IPW under MSM) Under Assumption 29.1 and Defini-
tion 29.2, the β in (29.12) equals
β = arg min
b
X
z2
X
z1
E

1(Z1 = z1)1(Z2 = z2)
e(z1, X0)e(z2, Z1, X1, X0){Y −f(z1, z2, X0; b)}2

.
The proof of Theorem 29.3 is similar to that of Theorem 29.2. I relegate
it to Problem 29.3.
Theorem 29.3 implies a simple estimation strategy based on weighted re-
gressions. For instance, under (29.11), we can fit WLS of Yi on (1, Z1i, Z2i, X0i)
with weights ˆe−1
1 (Z1i, X0i)ˆe−1
2i (Z2i, Zi1, X1i, X0i).
29.4.2
Structural nested model
A key problem of IPW is that it is not applicable if the overlap assumption
is violated. To address this challenge, Robins proposed the structural nested
model. Again, to simplify the presentation, I only review the version with two
time points.
Definition 29.3 (structural nested model) The conditional effect at time
point 1 is
E{Y (z1, 0) −Y (0, 0) | Z1 = z1, X0} = g1(z1, X0; β)
for all z1, and the conditional effect at time point 2 is
E{Y (z1, z2) −Y (z1, 0) | Z2 = z2, Z2 = z1, X1, X0} = g2(z2, z1, X1, X0; β)
for all z1, z2.

<!-- p.422 -->
396
29 Time-Varying Treatment and Confounding
In Definition 29.3, two logical restrictions are
g1(0, X0; β) = 0
and
g2(0, z1, X1, X0; β) = 0 for all z1.
Two leading choices of Definition 29.3 are below.
Example 29.2 Assume
(
g1(z1, X0; β) = β1z1,
g2(z2, z1, X1, X0; β) = (β2 + β3z1)z2.
Example 29.3 Assume
(
g1(z1, X0; β) = (β1 + βT
2X0)z1,
g2(z2, z1, X1, X0; β) = (β3 + β4z1 + βT
5X1)z2.
Compare Definitions 29.2 and 29.3. The structural nested model allows
for adjusting for the baseline covariates as well as the time-varying covari-
ates whereas the marginal structural model only allows for adjusting for the
baseline covariates. The estimation under Definition 29.3 is more involved. A
strategy is to estimate the parameter based on estimating equations.
I first introduce two important building blocks for discussing the estima-
tion. Define
U2(β) = Y −g2(Z2, Z1, X1, X0; β)
and
U1(β) = Y −g2(Z2, Z1, X1, X0; β) −g1(Z1, X0; β).
They are not directly computable from the data because they depend on the
true value of the parameter β. At the true value, they have the following
properties.
Lemma 29.1 Under Assumption 29.1 and Definition 29.3, we have
E{U2(β) | Z2, Z1, X1, X0}
=
E{U2(β) | Z1, X1, X0}
=
E{Y (Z1, 0) | Z1, X1, X0}
and
E{U1(β) | Z1, X0}
=
E{U1(β) | X0}
=
E{Y (0, 0) | X0}.
Lemma 29.1 involves a subtle notation Y (Z1, 0) because Z1 is random.
It should be read as Y (Z1, 0) = Z1Y (1, 0) + (1 −Z1)Y (0, 0). Based on the
definitions and Lemma 29.1, U1(β) acts as the control potential outcome before

<!-- p.423 -->
29.4 Multiple time points
397
receiving any treatment and U2(β) acts as the control potential outcome after
receiving the treatment at time point 1.
Proof of Lemma 29.1: Part 1. We have
E{U2(β) | Z2 = 1, Z1, X1, X0}
=
E{Y (Z1, 1) −g2(1, Z1, X1, X0; β) | Z2 = 1, Z1, X1, X0}
=
E{Y (Z1, 0) | Z2 = 1, Z1, X1, X0}
and
E{U2(β) | Z2 = 0, Z1, X1, X0}
=
E{Y (Z1, 0) −g2(0, Z1, X1, X0; β) | Z2 = 0, Z1, X1, X0}
=
E{Y (Z1, 0) | Z2 = 0, Z1, X1, X0}
so
E{U2(β) | Z2, Z1, X1, X0}
=
E{Y (Z1, 0) | Z2, Z1, X1, X0}
=
E{Y (Z1, 0) | Z1, X1, X0}
where the last identity follows from sequential ignorability. Since the last term
does not depend on Z2, we also have
E{U2(β) | Z2, Z1, X1, X0} = E{U2(β) | Z1, X1, X0}.
Part 2. Using the above results, we have
E{U1(β) | Z1, X0}
=
E{U2(β) −g1(Z1, X0; β) | Z1, X0}
(Definition 29.3)
=
E [E{U2(β) −g1(Z1, X0; β) | X1, Z1, X0} | Z1, X0]
(tower property)
=
E [E{Y (Z1, 0) −g1(Z1, X0; β) | X1, Z1, X0} | Z1, X0]
(part 1)
=
E{Y (Z1, 0) −g1(Z1, X0; β) | Z1, X0}
(tower property)
=
E{Y (0, 0) | Z1, X0}
(Definition 29.3)
=
E{Y (0, 0) | X0}
(sequential ignorability).
Since the last term does not depend on Z1, we also have
E{U1(β) | Z1, X0} = E{U1(β) | X0}.
□
With Lemma 29.1, we can prove Theorem 29.4 below.
Theorem 29.4 Under Assumption 29.1 and Definition 29.3,
E
h
h2(Z1, X1, X0){Z2 −e(1, Z1, X1, X0)}U2(β)
i
= 0
and
E
h
h1(X0){Z1 −e(1, X0)}U1(β)
i
= 0.
for any functions h1 and h2, provided that the moments exist.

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
