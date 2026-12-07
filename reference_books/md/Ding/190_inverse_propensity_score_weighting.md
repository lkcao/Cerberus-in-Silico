# VI Causal Mechanisms with Post-Treatment Variables > Time-Varying Treatment and Confounding > Inverse propensity score weighting

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 419-420. Cite as [Ding/190_inverse_propensity_score_weighting.md p.N].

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
