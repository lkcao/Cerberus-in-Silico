# II Randomized experiments > Matched-Pairs Experiment > Extension to the general matched experiment

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 139-141. Cite as [Ding/054_extension_to_the_general_matched_experiment.md p.N].

<!-- p.139 -->
7.7 Extension to the general matched experiment
113
7.7
Extension to the general matched experiment
It is straightforward to extend the MPE to the general matched experiment
with varying numbers of control units. Assume that we have n matched sets
indexed by i = 1, . . . , n. For the matched set i, we have 1+Mi units. The Mi’s
can vary. The total number of experimental units is N = n + Pn
i=1 Mi. Let
ij index the unit j within matched set i (i = 1, . . . , n and j = 1, . . . , Mi + 1).
Unit ij has potential outcomes Yij(1) and Yij(0) under the treatment and
control, respectively.
Within the matched set i (i = 1, . . . , n), the experimenter randomly selects
exactly one unit to receive the treatment with the rest Mi units receiving the
control. This general matched experiment is also a special case of the SRE
with n strata of size 1 + Mi (i = 1, . . . , n). Let Zij be the treatment indicator
for unit ij, which reveals one of the potential outcomes as
Yij = ZijYij(1) + (1 −Zij)Yij(0).
The average causal effect within the matched set i equals
τi = (Mi + 1)−1
1+Mi
X
j=1
{Yij(1) −Yij(0)}.
Since the general matched experiment is a SRE, an unbiased estimator of τi
is
ˆτi =
Mi+1
X
j=1
ZijYij −M −1
i
Mi+1
X
j=1
(1 −Zij)Yij
which is the difference in means of the outcomes within matched set i.
Below we discuss the statistical inference with the general matched exper-
iment.
7.7.1
FRT
As usual, we can always use the FRT to test the sharp null hypothesis
H0f : Yij(1) = Yij(0) for all i = 1, . . . , n; j = 1, . . . , Mi + 1.
Because the general matched experiment is a special case of the SRE with
many small strata, we can use the test statistics defined in Examples 5.4, 5.5,
7.2, 7.3, 7.4, as well as the estimators and the corresponding t-statistics from
the following two subsections.

<!-- p.140 -->
114
7 Matched-Pairs Experiment
7.7.2
Estimating the average of the within-strata effects
We first focus on estimating the average of the within-strata effects:
τ = n−1
n
X
i=1
τi.
It has an unbiased estimator
ˆτ = n−1
n
X
i=1
ˆτi.
Interestingly, we can show that Theorem 7.1 holds for the general matched
experiment, and so are other results for the MPE. In particular, we can use the
OLS fit of the ˆτi’s on the intercept to obtain the point and variance estimators
for τ. With covariates, we can use the OLS fit of the ˆτi’s on the intercept and
the ˆτX,i’s, where
ˆτX,i =
Mi+1
X
j=1
ZijXij −M −1
i
Mi+1
X
j=1
(1 −Zij)Xij
is the corresponding difference in means of the covariates within matched set
i.
7.7.3
A more general causal estimand
Importantly, the τ above is the average of the τi’s, which does not equal the
average causal effect for the N units in the experiment when the Mi’s vary.
The average causal effect equals
τ ′ = N −1
n
X
i=1
1+Mi
X
j=1
{Yij(1) −Yij(0)} =
n
X
i=1
1 + Mi
N
τi.
To unify the discussion, I consider the weighted causal effect
τw =
n
X
i=1
wiτi
with Pn
i=1 wi = 1, which includes τ as a special case with wi = n−1 and τ ′ as
a special case with wi = (1 + Mi)/N for i = 1, . . . , n. It is straightforward to
obtain an unbiased estimator
ˆτw =
n
X
i=1
wiˆτi,

<!-- p.141 -->
7.8 Homework Problems
115
and calculate its variance
var(ˆτw) =
n
X
i=1
w2
i var(ˆτi).
However, estimating the variance of ˆτw is quite tricky because the ˆτi’s are in-
dependent random variables without any replicates. This is a famous problem
in theoretical statistics studied by Hartley et al. (1969) and Rao (1970). Fog-
arty (2018a) also discussed this problem without recognizing these previous
works. I will give the final form of the variance estimator without detailing
the motivation:
ˆVw =
n
X
i=1
ci(ˆτi −ˆτw)2
where
ci =
w2
i
1−2wi
1 + Pn
i=1
w2
i
1−2wi
.
As a sanity check, ci reduces to {n(n −1)}−1 in the MPE with Mi = 1 and
wi = n−1. For simplicity, we focus on the case with wi < 1/2 for all i’s, that
is, there is no matched set containing more than half of the total weights. The
following theorem extends Theorem 7.1.
Theorem 7.3 Under the general matched experiment with varying Mi’s, if
wi < 1/2 for all i’s, then
E( ˆVw) −var(ˆτw) =
n
X
i=1
ci(τi −τw)2 ≥var(ˆτw) ≥0
with equality holding if the τi’s are constant.
Although the theoretical motivation for ˆVw is quite complicated, it is not
too difficult to verify Theorem 7.3 directly. I relegate the proof to Problem
7.9.
7.8
Homework Problems
7.1
The true variance of ˆτ in the MPE
Express var(ˆτ) in terms of the finite-population variances of the potential
outcomes.
7.2
A covariance estimator
Prove Theorem 7.2.
