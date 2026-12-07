# III Observational studies > The Doubly Robust or the Augmented Inverse Propensity Score Weighting Estimator for the Average Causal Effect > Some further discussion

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 203-204. Cite as [Ding/084_some_further_discussion.md p.N].

<!-- p.203 -->
12.5 Some further discussion
177
The two weighting estimators are much larger than the other two estimators.
Truncating the estimated propensity score at [0.1, 0.9], we obtain the following
estimators and bootstrap standard errors:
reg
HT
Hajek
DR
est
-0.017
-0.713
-0.054
-0.043
se
0.223
0.422
0.235
0.231
The Hajek estimator becomes much closer to the outcome regression and
doubly robust estimators, while the Horvitz–Thompson estimator is still an
outlier.
12.4
Some further discussion
Recall the proof of Theorem 12.1, the key for the double robustness property
is the product structure in
˜µdr
1 −E{Y (1)} = E
e(X) −e(X, α)
e(X, α)
× {µ1(X) −µ1(X, β1)}

,
which ensures that the estimation error is zero if either e(X) = e(X, α) or
µ1(X) = µ1(X, β1). This delicate structure renders the doubly robust estima-
tor possibly doubly fragile when both the propensity score and the outcome
models are misspecified. The product of two errors multiply to yield poten-
tially much larger errors. The simulation in Chapter 12.3.2 confirms this point.
Kang and Schafer (2007) criticized the doubly robust estimator based on
simulation studies. They found that the finite-sample performance of the dou-
bly robust estimator can be even wilder than the simple outcome regression
and IPW estimators. Despite the critique from Kang and Schafer (2007), the
doubly robust estimator has been a standard strategy in causal inference since
the seminal work of Scharfstein et al. (1999). Recently, it was resurrected in the
theoretical statistics and econometrics literature with a fancier name “double
machine learning” (Chernozhukov et al., 2018). The basic idea is to replace
the working models for the propensity score and outcome with machine learn-
ing tools which can be viewed as more flexible models than the traditional
parametric models.

<!-- p.204 -->
178
12 Doubly Robust Estimator
12.5
Homework problems
12.1
A sanity check
Consider the case in which the covariate is discrete X ∈{1, . . . , K} and the
parameter of interest is τ. Without imposing any model assumptions, the
estimated propensity score ˆe(X) equals ˆe[k] = ˆpr(Z = 1 | X = k), the pro-
portion of units receiving the treatment, and the estimated outcome means
are the sample means of the outcomes ˆ¯Y[k](1) = ˆE(Y | Z = 1, X = k)
and ˆ¯Y[k](0) =
ˆE(Y
| Z = 0, X = k) under treatment, within stratum
X = k (k = 1, . . . , K). Show that the stratified estimator, outcome regression
estimator, HT estimator, Hajek estimator, and doubly robust estimator are
all identical numerically.
12.2
An alternative form of the doubly robust estimator for τ
Motivated by (12.7), we have an alternative form of the doubly robust esti-
mator for µ1 = E{Y (1)}:
˜µdr2
1
=
E
h
Z{Y −µ1(X,β1)}
e(X,α)
i
E
h
Z
e(X,α)
i
+ E{µ1(X, β1)}.
Show that ˜µdr2
1
= µ1 if either e(X, α) = e(X) or µ1(X, β1) = µ1(X). Give the
analogous formula for estimating µ0. Give the sample analog of the doubly
robust estimator for τ based on these formulas.
Remark: This form of doubly robust estimator appeared in Robins et al.
(2007).
12.3
An upper bound of the bias of the doubly robust estimator
Consider the population version of the doubly robust estimator ˜µdr
1
for
E{Y (1)}. Show that
|˜µdr
1 −E{Y (1)}| ≤
s
E
{e(X) −e(X, α)}2
e(X, α)2

× E
h
{µ1(X) −µ1(X, β1)}2i
.
Find the analogous upper bound for the bias of ˜µdr
0 for E{Y (0)}.
Remark: You may find Section A.1.4 useful for the proof.
12.4
Data analysis of Example 10.1
Analyze the dataset cps1re74.csv using the methods discussed so far.
