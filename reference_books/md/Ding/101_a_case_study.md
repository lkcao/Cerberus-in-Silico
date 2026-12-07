# III Observational studies > Matching in Observational Studies > A case study

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 236-240. Cite as [Ding/101_a_case_study.md p.N].

<!-- p.236 -->
210
15 Matching in Observational Studies
where
ˆψT,i = Zi{Yi −ˆµ0(Xi)} −(1 −Zi)Ki/M{Yi −ˆµ0(Xi)}.
I leave the proof to Problem 15.1. Motivated by Otsu and Rai (2017), we
can view ˆτ mbc
T
as n/n1 multiplied by the sample average of the ˆψT,i’s, so an
intuitive variance estimator is
ˆV mbc
T
=
 n
n1
2 1
n2
n
X
i=1
( ˆψT,i −ˆτ mbc
T
n1/n)2 = 1
n2
1
n
X
i=1
( ˆψT,i −ˆτ mbc
T
n1/n)2.
Similar to the discussion in Section 15.3.2, we can compare the doubly
robust and bias-corrected matching estimators with the outcome regression
estimator. For the average causal effect on the treated units τT, recall the
outcome regression estimator
ˆτ reg
T
= n−1
1
n
X
i=1
Zi{Yi −ˆµ0(Xi)},
and the doubly robust estimator
ˆτ dr
T = ˆτ reg
T
−n−1
1
n
X
i=1
ˆe(Xi)
1 −ˆe(Xi)(1 −Zi) ˆRi.
Furthermore, we can verify that ˆτ mbc
T
has a form similar to ˆτ dr
T .
Proposition 15.4 The bias correction matching estimator for τT equals
ˆτ mbc
T
= ˆτ reg
T
−n−1
1
n
X
i=1
Ki
M (1 −Zi) ˆRi.
I leave the proof of Proposition 15.4 as Problem 15.3. Proposition 15.4
suggests that matching essentially uses Ki/M to estimate the odds of the
treatment given covariates.
15.5
A case study
15.5.1
Experimental data
Now I revisit the LaLonde data using Sekhon (2011)’s Matching package. We
have used this package several times for the dataset lalonde, and now we
will use its key function Match. The experimental part gives us the following
results:

<!-- p.237 -->
15.5 A case study
211
> library("car")
> library("Matching")
>
> ## Chapter
15.5.1
> ## experimental
data
> data("lalonde")
> y = lalonde$re78
> z = lalonde$treat
> x = as.matrix(lalonde[, c("age", "educ", "black",
+
"hisp", "married", "nodegr",
+
"re74", "re75")])
>
> ## analysis
the
randomized
experiment
> neymanols = lm(y ~ z)
> fisherols = lm(y ~ z + x)
> xc = scale(x)
> linols = lm(y ~ z*xc)
> resols = c(neymanols$coef [2],
+
fisherols$coef [2],
+
linols$coef [2],
+
sqrt(hccm(neymanols , type = "hc2")[2, 2]),
+
sqrt(hccm(fisherols , type = "hc2")[2, 2]),
+
sqrt(hccm(linols , type = "hc2")[2, 2]))
> resols = matrix(resols , 3, 2)
> rownames(resols) = c("neyman", "fisher", "lin")
> colnames(resols) = c("est", "se")
> resols
est
se
neyman
1794.343
670.9967
fisher
1676.343
677.0493
lin
1621.584
694.7217
All regression estimators show positive significant results on the job training
program. We can analyze the data as if it is an observational study based on
1-1 matching, yielding the following results:
> matchest.adj = Match(Y = y, Tr = z, X = x, BiasAdjust = TRUE)
> summary(matchest.adj)
Estimate ...
2119.7
AI SE ......
876.42
T-stat .....
2.4185
p.val ......
0.015583
Original
number of observations ..............
445
Original
number of treated
obs ...............
185
Matched
number of observations ...............
185
Matched
number of observations
(unweighted ).
268

<!-- p.238 -->
212
15 Matching in Observational Studies
Both the point estimator and standard error increase, but qualitatively, the
conclusion remains the same.
15.5.2
Observational data
Then I revisit the observational counterpart of the data:
> dat <- read.table("cps1re74.csv", header = TRUE)
> dat$u74 <- as.numeric(dat$re74 ==0)
> dat$u75 <- as.numeric(dat$re75 ==0)
> y = dat$re78
> z = dat$treat
> x = as.matrix(dat[, c("age", "educ", "black",
+
"hispan", "married", "nodegree",
+
"re74", "re75", "u74", "u75")])
If we use simple OLS estimators, the results are far from the experimental
benchmark and are sensitive to the specification of the regression:
> neymanols = lm(y ~ z)
> fisherols = lm(y ~ z + x)
> xc = scale(x)
> linols = lm(y ~ z*xc)
> resols = c(neymanols$coef [2],
+
fisherols$coef [2],
+
linols$coef [2],
+
sqrt(hccm(neymanols , type = "hc2")[2, 2]),
+
sqrt(hccm(fisherols , type = "hc2")[2, 2]),
+
sqrt(hccm(linols , type = "hc2")[2, 2]))
> resols = matrix(resols , 3, 2)
> rownames(resols) = c("neyman", "fisher", "lin")
> colnames(resols) = c("est", "se")
> resols
est
se
neyman
-8506.495
583.4426
fisher
1067.546
628.4389
lin
-4265.801
3211.7718
However, if we use 1-1 matching, the results almost recover those based on
the experimental data:
> matchest = Match(Y = y, Tr = z, X = x, BiasAdjust = TRUE)
> summary(matchest)
Estimate ...
1747.8
AI SE ......
916.59
T-stat .....
1.9068
p.val ......
0.056543
Original
number of observations ..............
16177
Original
number of treated
obs ...............
185

<!-- p.239 -->
15.5 A case study
213
Matched
number of observations ...............
185
Matched
number of observations
(unweighted ).
248
Ignoring the ties in the matched data, we can also use the matched-pairs
analysis, which again yields results similar to those based on the experimental
data:
> diff = y[matchest$index.treated] -
+
y[matchest$index.control]
> round(summary(lm(diff ~ 1))$coef[1, ], 2)
Estimate
Std. Error
t value
Pr(>|t|)
1581.44
558.55
2.83
0.01
>
> diff.x = x[matchest$index.treated , ] -
+
x[matchest$index.control , ]
> round(summary(lm(diff ~ diff.x))$coef[1, ], 2)
Estimate
Std. Error
t value
Pr(>|t|)
1842.06
578.37
3.18
0.00
15.5.3
Covariate balance checks
Moreover, we can use simple OLS to check covariate balance. Before matching,
the covariates are highly imbalanced, signified by many stars associated with
the coefficients.
> lm.before = lm(z ~ x)
> summary(lm.before)
Residuals:
Min
1Q
Median
3Q
Max
-0.18508
-0.01057
0.00303
0.01018
1.01355
Coefficients:
Estimate
Std. Error t value Pr(>|t|)
(Intercept)
1.404e-03
6.326e-03
0.222
0.8243
xage
-4.043e-04
8.512e-05
-4.750 2.05e-06 ***
xeduc
3.220e-04
4.073e-04
0.790
0.4293
xblack
1.070e-01
2.902e-03
36.871
< 2e-16 ***
xhispan
6.377e-03
3.103e-03
2.055
0.0399 *
xmarried
-1.525e-02
2.023e-03
-7.537 5.06e-14 ***
xnodegree
1.345e-02
2.523e-03
5.331
9.89e-08 ***
xre74
7.601e-07
1.806e-07
4.208
2.59e-05 ***
xre75
-1.231e-07
1.829e-07
-0.673
0.5011
xu74
4.224e-02
3.271e-03
12.914
< 2e-16 ***
xu75
2.424e-02
3.399e-03
7.133
1.02e-12 ***
However, after matching, the covariates are well-balanced, signified by the
absence of stars for all coefficients.
> lm.after = lm(z ~ x,

<!-- p.240 -->
214
15 Matching in Observational Studies
+
subset = c(matchest$index.treated ,
+
matchest$index.control ))
> summary(lm.after)
Residuals:
Min
1Q
Median
3Q
Max
-0.66864
-0.49161
-0.03679
0.50378
0.65122
Coefficients:
Estimate
Std. Error t value Pr(>|t|)
(Intercept)
6.003e-01
2.427e-01
2.474
0.0137 *
xage
3.199e-03
3.427e-03
0.933
0.3511
xeduc
-1.501e-02
1.634e-02
-0.918
0.3590
xblack
6.141e-05
7.408e-02
0.001
0.9993
xhispan
1.391e-02
1.208e-01
0.115
0.9084
xmarried
-1.328e-02
6.729e-02
-0.197
0.8437
xnodegree
-3.023e-02
7.144e-02
-0.423
0.6723
xre74
6.754e-06
9.864e-06
0.685
0.4939
xre75
-9.848e-06
1.279e-05
-0.770
0.4417
xu74
2.179e-02
1.027e-01
0.212
0.8321
xu75
-2.642e-02
8.327e-02
-0.317
0.7512
15.6
Discussion
With many covariates, matching based on the original covariates may suffer
from the curse of dimensionality. Rosenbaum and Rubin (1983b) suggested
to use matching based on the estimated propensity score. Abadie and Imbens
(2016) provided a form theory for this strategy.
15.7
Homework Problems
15.1
Linear expansions of the bias-corrected estimators
Prove Propositions 15.1 and 15.3.
15.2
Doubly robust form of the bias-corrected matching estimator for τ
Prove Proposition 15.2.
15.3
Doubly robust form of the bias-corrected matching estimator for τt
Prove Proposition 15.4.
