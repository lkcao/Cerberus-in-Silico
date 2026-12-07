# III Observational studies > Matching in Observational Studies > Matching estimator for the average causal effect

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 232-235. Cite as [Ding/099_matching_estimator_for_the_average_causal_effect.md p.N].

<!-- p.232 -->
206
15 Matching in Observational Studies
5.
It is hard to avoid the above problem. For example, if Xi ∼
N(0, Ip), Xk ∼N(0, Ip), and Xi
Xk, then
(Xi −Xk)T(Xi −Xk) ∼2χ2
p
which has mean 2p and variance 8p (see Chapter A.1.3). The-
ory shows that with large p, imperfect matching causes a large
bias in causal effect estimation. This suggests that if p is large,
we must do some dimension reduction before matching. Rosen-
baum and Rubin (1983b) proposed to use matching based on the
propensity score. With the estimated propensity score, we find
pairs of units {i, m(i)} with small values of |ˆe(Xi) −ˆe(Xm(i))| or
|logit{ˆe(Xi)} −logit{ˆe(Xm(i))}|2, i.e., we have a one-dimensional
matching problem.
15.3
Matching estimator for the average causal effect
In a sequence of papers, Abadie and Imbens (AI) rigorously characterized the
asymptotic properties of the matching estimator and proposed the correspond-
ing large-sample confidence intervals for the average causal effect. They chose
the standard setup for observational studies with {Xi, Zi, Yi(1), Yi(0)}n
i=1
IID
∼
{X, Z, Y (1), Y (0)}.
15.3.1
Point estimation and bias correction
AI focused on 1-M matching with replacement. For a treated unit i, we can
simply impute the potential outcome under the treatment as ˆYi(1) = Yi, and
impute the potential outcome under the control as
ˆYi(0) = M −1 X
k∈Ji
Yk,
where Ji is the set of matched units from the control group for unit i. For
example, we can compute d(Xi, Xk) for all k in the control group, and then
define Ji as the indices of k with the M smallest values of d(Xi, Xk).
For a control unit i, we simply impute the potential outcome under the
control as ˆYi(0) = Yi, and impute the potential outcome under the treatment
as
ˆYi(1) = M −1 X
k∈Ji
Yk,
where Ji is the set of matched units from the treatment group for unit i.
2Define logit(w) = log
w
1−w . The logit function is a map from [0, 1] to (−∞, ∞).

<!-- p.233 -->
15.3 Matching estimator for the average causal effect
207
The matching estimator is
ˆτ m = n−1
n
X
i=1
{ ˆYi(1) −ˆYi(0)}.
AI showed that ˆτ m has non-negligible bias especially when X is multidi-
mensional and the number of control units is comparable to the number of
treated units. Through some technical derivations, they proposed the following
estimator for the bias:
ˆB = n−1
n
X
i=1
ˆBi
where
ˆBi = (2Zi −1)M −1 X
k∈Ji
{ˆµ1−Zi(Xi) −ˆµ1−Zi(Xk)}
with {ˆµ1(Xi), ˆµ0(Xi)} being the predicted outcomes by, for example, OLS fits.
For a treated unit with Zi = 1, the estimated bias is
ˆBi = M −1 X
k∈Ji
{ˆµ0(Xi) −ˆµ0(Xk)}
which corrects the discrepancy in predicted control potential outcomes due to
the mismatch in covariates; for a control unit with Zi = 0, the estimated bias
is
ˆBi = −M −1 X
k∈Ji
{ˆµ1(Xi) −ˆµ1(Xk)}
which corrects the discrepancy in predicted treated potential outcomes due to
the mismatch in covariates.
The final bias-corrected matching estimator is
ˆτ mbc = ˆτ m −ˆB,
which has the following linear expansion.
Proposition 15.1 We have
ˆτ mbc = n−1
n
X
i=1
ˆψi
(15.1)
where
ˆψi = ˆµ1(Xi) −ˆµ0(Xi) + (2Zi −1)(1 + Ki/M){Yi −ˆµZi(Xi)}
with Ki being the times that unit i is used as a match.

<!-- p.234 -->
208
15 Matching in Observational Studies
The linear expansion in Proposition 15.1 follows from simple but tedious
algebra. I leave its proof as Problem 15.1. The linear expansion motivates a
simple variance estimator
ˆV mbc = 1
n2
n
X
i=1
( ˆψi −ˆτ mbc)2,
by viewing ˆτ mbc as sample averages of the ˆψi’s. Abadie and Imbens (2008)
first showed that the simple bootstrap by resampling the original data does
not work for estimating the variance of the matching estimators, but their pro-
posed variance estimation procedure is not easy to implement. Otsu and Rai
(2017) proposed to bootstrap the ˆψi’s in the linear expansion. However, Otsu
and Rai (2017)’s bootstrap essentially yields the variance estimator ˆV mbc,
which is simple to calculate.
15.3.2
Connection with the doubly robust estimators
The bias-corrected matching estimators and the doubly robust estimators are
closely related. They both equal the outcome regression estimator with some
modifications based on the residuals
ˆRi =
(
Yi −ˆµ1(Xi)
if Zi = 1;
Yi −ˆµ0(Xi)
if Zi = 0.
For the average causal effect τ, recall the outcome regression estimator
ˆτ reg = n−1
n
X
i=1
{ˆµ1(Xi) −ˆµ0(Xi)}
and the doubly robust estimator
ˆτ dr = ˆτ reg + n−1
n
X
i=1
(
Zi ˆRi
ˆe(Xi) −(1 −Zi) ˆRi
1 −ˆe(Xi)
)
.
Furthermore, we can verify that ˆτ mbc has a form similar to ˆτ dr.
Proposition 15.2 The bias-corrected matching estimator for τ equals
ˆτ mbc = ˆτ reg + n−1
n
X
i=1

1 + Ki
M

Zi ˆRi −

1 + Ki
M

(1 −Zi) ˆRi

.
I leave the proof of Proposition 15.2 as Problem 15.2. From Proposi-
tion 15.2, we can view matching as a nonparametric method to estimate the
propensity score, and the resulting bias-corrected matching estimator as a
doubly robust estimator. For instance, 1 + Ki/M should be close to 1/ˆe(Xi).
When a treated unit has a small e(Xi), the resulting weight based on the

<!-- p.235 -->
15.4 Matching estimator for the average causal effect on the treated
209
estimated propensity score 1/ˆe(Xi) will be large, and at the same time, it
will be matched to many control units, resulting in large Ki and thus large
1+Ki/M. However, this connection also raised an obvious question regarding
matching. With a fixed M, the estimator 1 + Ki/M for 1/e(Xi) will be very
noisy. Allowing M to grow with the sampling size is likely to improve the
matching-based nonparametric estimator for the propensity score and thus
improve the asymptotic properties of the matching and bias-corrected match-
ing estimators. Lin et al. (2023) provided a formal theory that once we allow
M to grow at a proper rate, the bias-corrected matching estimator ˆτ mbc can
achieve similar properties as the doubly robust estimator.
15.4
Matching estimator for the average causal effect on
the treated
For the average causal effect on the treated
τT = E(Y | Z = 1) −E{Y (0) | Z = 1},
we only need to impute the missing potential outcomes under control for all
the treated units, resulting in the following estimator
ˆτ m
T = n−1
1
n
X
i=1
Zi{Yi −ˆYi(0)}.
Again it is biased with multidimensional X. Otsu and Rai (2017) propose to
estimate its bias by
ˆBT = n−1
1
n
X
i=1
Zi ˆBT,i
where
ˆBT,i = M −1 X
k∈Ji
{ˆµ0(Xi) −ˆµ0(Xk)}
corrects the bias due to the mismatch of covariates for a treated unit with
Zi = 1.
The final bias-corrected estimator is
ˆτ mbc
T
= ˆτ m
T −ˆBT,
which has the following linear expansion.
Proposition 15.3 We have
ˆτ mbc
T
= n−1
1
n
X
i=1
ˆψT,i,
(15.2)
