# III Observational studies > The Central Role of the Propensity Score in Observational Studies for Causal Effects

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 179-180. Cite as [Ding/075_the_central_role_of_the_propensity_score_in_obse.md p.N].

<!-- p.179 -->
11
The Central Role of the Propensity Score
in Observational Studies for Causal Effects
Rosenbaum and Rubin (1983b) proposed the key concept propensity score and
discussed its role in causal inference with observational studies. It is one of
the most cited papers in statistics, and Titterington (2013) listed it as the
second most cited paper published in Biometrika during the past 100 years.
Its number of citations has grown very fast in recent years.
Under the IID sampling assumption, we have four random variables as-
sociated with each unit: {X, Z, Y (1), Y (0)}. Following the basic probability
rules, we can factorize the joint distribution as
pr{X, Z, Y (1), Y (0)}
=
pr(X) × pr{Y (1), Y (0) | X} × pr{Z | X, Y (1), Y (0)},
where
1.
pr(X) is the covariate distribution,
2.
pr{Y (1), Y (0) | X} is the outcome distribution conditional on the
covariates X,
3.
pr{Z | X, Y (1), Y (0)} is the treatment distribution conditional on
the covariates X, also known as the treatment assignment mecha-
nism.
Usually, we do not want to model the covariates because they are background
information happening before the treatment and outcome. If we want to go
beyond the outcome model, then we must focus on the treatment assignment
mechanism, which leads to the definition of the propensity score.
Definition 11.1 (propensity score) Define
e(X, Y (1), Y (0)) = pr{Z = 1 | X, Y (1), Y (0)}
as the propensity score. Under strong ignorability, we have
e(X, Y (1), Y (0)) = pr{Z = 1 | X, Y (1), Y (0)} = pr(Z = 1 | X),
so the propensity score reduces to
e(X) = pr(Z = 1 | X),
153

<!-- p.180 -->
154
11 Propensity Score
the conditional probability of receiving the treatment given the observed covari-
ates.
Rosenbaum and Rubin (1983b) used e(X) = pr(Z = 1 | X) as the defi-
nition of the propensity score because they focused on observational studies
under strong ignorability. It is sometimes helpful to view e(X, Y (1), Y (0)) =
pr{Z = 1 | X, Y (1), Y (0)} as the general definition of the propensity score
even when strong ignorability fails. See Problem 11.1 for more details.
Following Rosenbaum and Rubin (1983b), this chapter will demonstrate
that e(X) is a key quantity in causal inference with observational studies
under ignorability.
11.1
The propensity score as a dimension reduction tool
11.1.1
Theory
Theorem 11.1 If Z
{Y (1), Y (0)} | X, then Z
{Y (1), Y (0)} | e(X).
Theorem 11.1 states that if strong ignorability holds conditional on co-
variates X, then it also holds conditional on the scalar propensity score e(X).
The ignorability requires conditioning on many background characteristics X
of the units, but Theorem 11.1 implies that conditioning on the propensity
score e(X) removes all confounding induced by covariates X. The original co-
variates X can be general and have many dimensions, but the propensity score
e(X) is a one-dimensional scalar variable bounded between 0 and 1. There-
fore, the propensity score reduces the dimension of the original covariates but
still maintains the ignorability. As a statistical terminology, we can view the
propensity score as a dimensional reduction tool. We will first prove Theorem
11.1 below and then give an application of the dimension reduction property
of the propensity score.
Proof of Theorem 11.1: By the definition of conditional independence, we
need to show that
pr{Z = 1 | Y (1), Y (0), e(X)} = pr{Z = 1 | e(X)}.
(11.1)
