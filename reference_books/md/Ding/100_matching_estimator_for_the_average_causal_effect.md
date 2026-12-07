# III Observational studies > Matching in Observational Studies > Matching estimator for the average causal effect on the treated

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 235-236. Cite as [Ding/100_matching_estimator_for_the_average_causal_effect.md p.N].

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
