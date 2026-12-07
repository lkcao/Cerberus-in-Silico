# III Observational studies > Using the Propensity Score in Regressions for Causal Effects > Homework problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 226-229. Cite as [Ding/095_homework_problems.md p.N].

<!-- p.226 -->
200
14 Using the Propensity Score in Regressions for Causal Effects
the coefficient of Zi in the WLS fit of Yi on (1, Zi, Xi, ZiXi) with weights
defined in (14.2). Similarly, this estimator equals the regression estimator
ˆτ reg
T,wls = ˆ¯Y (1) −1
n1
n
X
i=1
Ziµ0(Xi, ˆβ0),
which also equals the doubly robust estimator
ˆτ dr
T,wls = ˆτ reg
T,wls −1
n1
n
X
i=1
ˆo(Xi)(1 −Zi){Yi −µ0(Xi, ˆβ0)}.
Theorem 14.3 If ˆ¯X(1) = 0 and µ0(Xi, ˆβ0) = ˆβ00 + ˆβT
0xXi based on the WLS
fit of Yi on (1, Zi, Xi, ZiXi) with weights (14.2), then
ˆτ dr
T,wls = ˆτ reg
T,wls = ˆβ10 −ˆβ00,
which is the coefficient of Zi in the WLS fit.
Proof of Theorem 14.3: Based on the WLS fits in the treatment and control
groups, we have
n
X
i=1
Zi(Yi −ˆβ10 −ˆβT
1xXi)
=
0,
(14.3)
n
X
i=1
ˆo(Xi)(1 −Zi)(Yi −ˆβ00 −ˆβT
0xXi)
=
0.
(14.4)
The second result (14.4) ensures that ˆτ dr
T,wls = ˆτ reg
T,wls. Both reduces to
ˆ¯Y (1) −1
n1
n
X
i=1
Zi(ˆβ00 + ˆβT
0xXi) = 1
n1
n
X
i=1
Zi(Yi −ˆβ00 −ˆβT
0xXi).
With covariates centered at ˆ¯X(1) = 0, the first result (14.3) implies that
ˆ¯Y (1) = ˆβ10 which further simplifies the estimator to ˆβ10 −ˆβ00.
□
14.3
Homework problems
14.1
Hajek estimators as WLS estimators
Prove Propositions 14.1 and 14.2.
Remark: These are special cases of Problem B.3 on the univariate WLS.

<!-- p.227 -->
14.3 Homework problems
201
14.2
Predictive estimator and doubly robust estimator
Another outcome regression estimator is the predictive estimator
ˆτ pred = ˆµpred
1
−ˆµpred
0
where
ˆµpred
1
= 1
n
n
X
i=1
n
ZiYi + (1 −Zi)µ1(Xi, ˆβ1)
o
and
ˆµpred
0
= 1
n
n
X
i=1
n
Ziµ0(Xi, ˆβ1) + (1 −Zi)Yi
o
.
It differs from the outcome regression estimator discussed before in that it
only predicts the counterfactual outcomes but not the observed outcomes.
Show that the doubly robust estimator equals ˆτ pred if (µ1(Xi, ˆβ1), µ0(Xi, ˆβ1)) =
(ˆβ10 + ˆβT
1xXi, ˆβ00 + ˆβT
0xXi) are from the WLS fits of Yi on (1, Xi) based on
the treated and control data, respectively, with weights
wi = Zi/ˆo(Xi) + (1 −Zi)ˆo(Xi) =
(
1
ˆo(Xi) = 1−ˆe(Xi)
ˆe(Xi)
if Zi = 1;
ˆo(Xi) =
ˆe(Xi)
1−ˆe(Xi)
if Zi = 0.
(14.5)
Remark: Cao et al. (2009) and Vermeulen and Vansteelandt (2015) moti-
vated the weights in (14.5) from other more theoretical perspectives.
14.3
Weighted logistic regression with a binary outcome
With a binary outcome, we can replace linear outcome models with logistic
outcome models. Show that with weights in the logistic regressions, the doubly
robust estimators equal the outcome regression estimator. The result holds for
both τ and τT.
14.4
Causal inference with a misspecified linear regression
Define the population OLS of Y on (1, Z, X) as
(β0, β1, β2) = arg min
b0,b1,b2 E(Y −b0 −b1Z −bT
2X)2.
Recall that e(X) = pr(Z = 1 | X) is the propensity score, and define ˜e(X) =
γ0 + γT
1X as the OLS projection of Z on X with
(γ0, γ1) = arg min
c0,c1 E(Z −c0 −cT
1X)2.
1.
Show that
β1 = E[ ˜w(X){µ1(X) −µ0(X)}]
E{ ˜w(X)}
+ E[{e(X) −˜e(X)}µ0(X)]
E{ ˜w(X)}
where ˜w(X) = e(X){1 −˜e(X)}.

<!-- p.228 -->
202
14 Using the Propensity Score in Regressions for Causal Effects
2.
When X contains the dummy variables for a discrete covariate,
show that
β1 = E[w(X){µ1(X) −µ0(X)}]
E{w(X)}
where w(X) = e(X){1 −e(X)} is the overlap weight introduced in
Chapter 13.4.
Remark: Vansteelandt and Dukes (2022) gave the formula in part 1 without
a detailed proof. The result in part 2 was derived many times in the literature
(e.g., Angrist, 1998; Ding, 2021).
14.5
Analyzing a dataset from the Karolinska Institute
Revisit Problem 12.5. Estimate τO and τ based on the methods introduced in
this Chapter.
14.6
Recommended reading
Kang and Schafer (2007) gave a critical review of the doubly robust estimator,
using simulation to compare it with many other estimators. Robins et al.
(2007) gave a very insightful comment on Kang and Schafer (2007).

<!-- p.229 -->
15
Matching in Observational Studies
Matching has a long history in empirical research. W. Cochran and D. Rubin
popularized it in statistical causal inference. Cochran and Rubin (1973) is
an early review paper. Rubin (2006b) collects Rubin’s contributions to this
topic. This chapter also discusses modern contributions by Abadie and Imbens
(2006, 2008, 2011) based on the asymptotic analysis of matching estimators.
15.1
A simple starting point: many more control units
      treated group              
 
 
 
 
       control group
X1
X2
Xn1
Xm(1)
Xm(2)
Xm(n1)
⋮
FIGURE 15.1: Illustration of matching in observational studies
203
