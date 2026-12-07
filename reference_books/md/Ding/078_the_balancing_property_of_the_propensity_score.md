# III Observational studies > The Central Role of the Propensity Score in Observational Studies for Causal Effects > The balancing property of the propensity score

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 189-190. Cite as [Ding/078_the_balancing_property_of_the_propensity_score.md p.N].

<!-- p.189 -->
11.3 The balancing property of the propensity score
163
11.3
The balancing property of the propensity score
11.3.1
Theory
Theorem 11.3 The propensity score satisfies
Z
X | e(X).
Moreover, for any function h(·), we have
E
Zh(X)
e(X)

= E
(1 −Z)h(X)
1 −e(X)

(11.2)
provided the existence of the moments on both sides of (11.2).
Theorem 11.3 does not require the ignorability assumption. It is about
the treatment Z and covariates X only. The first part of Theorem 11.3 states
that conditional on the propensity score, the treatment indicator, and the
covariates are independent. Therefore, within the same level of the propensity
score, the covariate distributions are balanced across the treatment and control
groups. The second part of Theorem 11.3 states that an equivalent form of
covariate balance based on the weighting form. I give a proof of Theorem 11.3
below.
Proof of Theorem 11.3: First, we show Z
X | e(X), that is,
pr{Z = 1 | X, e(X)} = pr{Z = 1 | e(X)}.
(11.3)
Following similar steps as the proof of Theorem 11.1, we can show that the
left-hand side of (11.3) equals
pr{Z = 1 | X, e(X)} = pr(Z = 1 | X) = e(X),
and the right-hand side of (11.3) equals
pr{Z = 1 | e(X)}
=
E{Z | e(X)}
=
E
h
E{Z | X, e(X)} | e(X)
i
=
E
h
E{Z | X} | e(X)
i
=
E
h
e(X) | e(X)
i
=
e(X).
Therefore, (11.3) holds.
Second, we show (11.2). We can use similar steps as the proof of Theorem
11.2. But given Theorem 11.2, we have a simpler proof. If we view h(X) as an
outcome, then its two potential outcomes are identical and ignorability holds:
Z
{h(X), h(X)} | X. The difference between the left-hand and right-hand
sides of (11.2) is the average causal effect of Z on h(X), which is zero.
□

<!-- p.190 -->
164
11 Propensity Score
11.3.2
Covariate balance check
The proof of Theorem 11.3 is simple. But Theorem 11.3 has useful implications
for the statistical analysis. Before getting access to the outcome data, we can
check whether the propensity score model is specified well enough to ensure
the covariate balance in the data. Rubin (2007) viewed this as the design stage
of the observational study, and Rubin (2008) argued that this can result in
more objective causal inference because the design stage does not involve the
values of the outcomes.1
In the propensity score stratification, we have the discretized estimated
propensity score ˆe′(X) and approximately
Z
X | ˆe′(X) = ek
(k = 1, . . . , K).
Therefore, we can check whether the covariate distributions are the same
across the treatment and control groups within each stratum of the discretized
estimated propensity score.
In propensity score weighting, we can view h(X) as a pseudo outcome and
estimate the average causal effect on h(X). Because the true average causal
effect on h(X) is 0, the estimate should not be significantly different from 0.
A canonical choice of h(X) is X.
Let us revisit Example 10.3 again. Based on propensity score stratifica-
tion with K = 5, all the covariates are well-balanced across the treatment
and control groups. Similar results hold for the Hajek estimator. The only
exception is Food_Stamp, the 7th covariate in Figure 11.2. Figure 11.2 shows
the balance-checking results.
11.4
Homework Problems
11.1
Another version of Theorem 11.1
Prove that
Z
{Y (1), Y (0), X} | e(X, Y (1), Y (0)).
(11.4)
Remark: This result holds without assuming strong ignorability. It implies
that
Z
{Y (1), Y (0)} | {X, e(X, Y (1), Y (0)}.
Rosenbaum (2020) and Rosenbaum and Rubin (2023) pointed out the result
in (11.4) and called e(X, Y (1), Y (0)) the principal unobserved covariate.
1While this is a useful recommendation in practice, it is not entirely clear how to quantify
the objectiveness.
