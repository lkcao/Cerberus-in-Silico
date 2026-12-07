# IV Difficulties and challenges of observational studies > Sensitivity Analysis for the Average Causal Effect with Unmeasured Confounding > Homework Problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 280-283. Cite as [Ding/121_homework_problems.md p.N].

<!-- p.280 -->
254
18 Sensitivity Analysis for Average Causal Effect
TABLE 18.2: Sensitivity analysis for the average causal effect
1/2
1/1.7
1/1.5
1/1.3
1
1.3
1.5
1.7
2
1/2
11.62
10.44
9.40
8.03
4.96
0.97
-1.69
-4.35
-8.34
1/1.7
9.22
8.05
7.00
5.64
2.57
-1.42
-4.08
-6.75
-10.74
1/1.5
7.63
6.45
5.41
4.05
0.97
-3.02
-5.68
-8.34
-12.33
1/1.3
6.03
4.86
3.81
2.45
-0.62
-4.61
-7.27
-9.94
-13.93
1
3.64
2.47
1.42
0.06
-3.01
-7.01
-9.67
-12.33
-16.32
1.3
1.80
0.63
-0.42
-1.78
-4.85
-8.85
-11.51
-14.17
-18.16
1.5
0.98
-0.19
-1.24
-2.60
-5.67
-9.66
-12.33
-14.99
-18.98
1.7
0.36
-0.82
-1.86
-3.23
-6.30
-10.29
-12.95
-15.61
-19.60
2
-0.35
-1.52
-2.57
-3.93
-7.00
-10.99
-13.65
-16.32
-20.31
18.4
Homework Problems
18.1
Proof of Theorem 18.1
Prove Theorem 18.1.
18.2
Proof of Theorem 18.2
Prove Theorem 18.2.
18.3
Standard errors in sensitivity analysis
Chapter 18.3.2 only presents the point estimates. Report the corresponding
bootstrap standard errors.
18.4
Sensitivity analysis for the average causal effect on the treated units τT
This problem extends Chapter 13 to allow for unmeasured confounding for
estimating
τT = E{Y (1) −Y (0) | Z = 1} = E(Y | Z = 1) −E{Y (0) | Z = 1}.
We can easily estimate E(Y
| Z = 1) by the sample moment, ˆµt1 =
Pn
i=1 ZiYi/ Pn
i=1 Zi. The only counterfactual term is E{Y (0) | Z = 1}. There-
fore, we only need the sensitivity parameter ε0(X). We have the following two
identification formulas with a known ε0(X).
Theorem 18.3 With known ε0(X), we have
E{Y (0) | Z = 1}
=
E {Zµ0(X)ε0(X)} /e
=
E

e(X)ε0(X)
1 −Z
1 −e(X)Y

/e,
where e = pr(Z = 1)

<!-- p.281 -->
18.4 Homework Problems
255
Prove Theorem 18.3.
Remark: Theorem 18.3 motivates using ˆτ ∗
t = ˆµt1 −ˆµ∗
t0 to estimate τt,
where
ˆµreg
t0
=
n−1
1
n
X
i=1
Ziε0(Xi)ˆµ0(Xi),
ˆµht
t0
=
n−1
1
n
X
i=1
ε0(Xi)ˆo(Xi)(1 −Zi)Yi,
ˆµhaj
t0
=
n
X
i=1
ε0(Xi)ˆo(Xi)(1 −Zi)Yi/
n
X
i=1
ˆo(Xi)(1 −Zi),
with ˆo(Xi) = ˆe(Xi)/{1 −ˆe(Xi)} being the estimated conditional odds of
the treatment given the observed covariates. Moreover, we can construct the
doubly robust estimator ˆτ dr
t = ˆµt1 −ˆµdr
t0 for τt, where
ˆµdr
t0 = ˆµht
t0 −n−1
1
n
X
i=1
ε0(Xi) ˆe(Xi) −Z
1 −ˆe(Xi) ˆµ0(Xi).
Lu and Ding (2023) provide more details.
18.5
R code
Implement the estimators in Problem 18.4. Analyze the data used in Chapter
18.3.2.
18.6
Recommended reading
Rosenbaum and Rubin (1983a) and Imbens (2003) are two classic papers on
sensitivity analysis which, however, involve more complicated procedures.

<!-- p.282 -->

<!-- p.283 -->
19
Rosenbaum-Style p-Values for Matched
Observational Studies with Unmeasured
Confounding
Rosenbaum (1987b) introduced a sensitivity analysis technique for matched
observational studies. Although it works for general matched studies (Rosen-
baum, 2002b), the theory is most elegant for one-to-one matching. Different
from Chapters 17 and 18, Rosenbaum-type sensitivity analysis works best
for matched observational studies for testing the sharp null hypothesis of no
individual treatment effect.
19.1
A model for sensitivity analysis with matched data
Consider a matched observational study, with (i, j) indexing unit j in pair i
(i = 1, . . . , n; j = 1, 2). With exactly matched pairs, unit (i, 1) and unit (i, 2)
have the same covariates Xi. Assume IID sampling, and extend Definition
11.1 to define the propensity score as
eij = pr{Zij = 1 | Xi, Yij(1), Yij(0)}.
Let Si = {Yi1(1), Yi1(0), Yi2(1), Yi2(0)} denote the set of all potential outcomes
within pair i. Conditioning on the event that Zi1 + Zi2 = 1, we have
πi1
=
pr{Zi1 = 1 | Xi, Si, Zi1 + Zi2 = 1}
=
pr{Zi1 = 1, Zi2 = 0 | Xi, Si}
pr{Zi1 + Zi2 = 1 | Xi, Si}
=
pr{Zi1 = 1, Zi2 = 0 | Xi, Si}
pr{Zi1 = 1, Zi2 = 0 | Xi, Si} + pr{Zi1 = 0, Zi2 = 1 | Xi, Si}
=
ei1(1 −ei2)
ei1(1 −ei2) + (1 −ei1)ei2
Define oij = eij/(1 −eij) as the odds of the treatment for unit (i, j), and we
have
πi1 =
oi1
oi1 + oi2
.
257
