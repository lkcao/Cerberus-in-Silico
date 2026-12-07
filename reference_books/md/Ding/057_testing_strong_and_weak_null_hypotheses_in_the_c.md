# II Randomized experiments > Unification of the Fisherian and Neymanian Inferences in Randomized Experiments > Testing strong and weak null hypotheses in the CRE

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 145-147. Cite as [Ding/057_testing_strong_and_weak_null_hypotheses_in_the_c.md p.N].

<!-- p.145 -->
8
Unification of the Fisherian and Neymanian
Inferences in Randomized Experiments
Chapters 3–7 cover both the Fisherian and Neymanian inferences for different
types of experiments. The Fisherian perspective focuses on the finite-sample
exact p-values for testing the strong null hypothesis of no causal effects for
any units whatsoever, whereas the Neymanian perspective focuses on unbiased
estimation with a conservative large-sample confidence interval for the average
causal effect. Both of them are justified by the physical randomization which
is ensured by the design of the experiments. Because of this, they are both
called randomization-based inference or design-based inference. Because they
concern a finite population of units in the experiments, they are also called
finite-population inference. They are related but also have distinct features.
In 1935, Neyman presented his seminal paper on randomization-based in-
ference to the Royal Statistical Society. His paper (Neyman, 1935) was at-
tacked by Fisher in the discussion session. Sabbaghi and Rubin (2014) re-
viewed this famous Neyman–Fisher controversy and presented some new re-
sults for this old problem. Instead of going to the philosophical issues, this
chapter tries to provide a unified discussion.
8.1
Testing strong and weak null hypotheses in the CRE
Let us revisit the treatment-control CRE. The Fisherian perspective focuses
on testing the strong null hypothesis
H0f : Yi(1) = Yi(0) for all units i = 1, . . . , n.
The FRT delivers a finite-sample exact pfrt defined in (3.2).
By duality of the confidence interval and hypothesis testing, the Neyma-
nian perspective gives a test for the weak null hypothesis
H0n : τ = 0 ⇐⇒H0n : ¯Y (1) = ¯Y (0)
based on
t =
ˆτ
p
ˆV
.
119

<!-- p.146 -->
120
8 Unification of Fisherian and Neymanian Inferences
By the CLT of ˆτ and the conservativeness of the variance estimator, we have
t =
s
var(ˆτ)
ˆV
×
ˆτ
p
var(ˆτ)
→C × N(0, 1)
in distribution, where C is smaller than or equal to 1 but depends on the un-
known potential outcomes. Using N(0, 1) quantiles for the studentized statistic
t, we have a conservative large-sample test for H0n.
Furthermore, Ding and Dasgupta (2017) show that the FRT with the stu-
dentized statistic t has the dual guarantees:
1.
pfrt is finite-sample exact under H0f;
2.
pfrt is asymptotically conservative under H0n.
Importantly, this is a feature of the studentized statistic t. Ding and Das-
gupta (2017) showed that the FRT with other test statistics may not have
the dual guarantees. In particular, the FRT with ˆτ may be asymptotically
anti-conservative under H0n. I give some heuristics below to illustrate the
importance of studentization in the FRT.
Under H0n, we have
ˆτ
·∼N

0, S2(1)
n1
+ S2(0)
n0
−S2(τ)
n

.
The FRT pretends that the Science Table is (Yi, Yi)n
i=1 induced by H0f, so the
randomization distribution of ˆτ is
(ˆτ)π
·∼N

0, s2
n1
+ s2
n0

,
where (·)π denotes the randomization distribution1 and s2 is the sample vari-
ance of the observed outcomes. Based on (3.7) in Chapter 3, we can approxi-
mate the asymptotic variance of (ˆτ)π under H0f as
s2
n1
+ s2
n0
=
n
n1n0
n1 −1
n −1
ˆS2(1) + n0 −1
n −1
ˆS2(0) +
n1n0
n(n −1) ˆτ 2

≈
ˆS2(1)
n0
+
ˆS2(0)
n1
≈
S2(1)
n0
+ S2(0)
n1
,
which does not match the asymptotic variance of ˆτ. Ideally, we should compute
the p-value under H0n based on the true distribution of ˆτ, which, however,
depends on the unknown potential outcomes. In contrast, we use the FRT to
compute the pfrt based on the permutation distribution (ˆτ)π, which does not
1π is a standard notation for a random permutation.

<!-- p.147 -->
8.3 Covariate-adjusted FRTs in the CRE
121
match the true distribution of ˆτ under H0n even with large samples. Therefore,
the FRT with ˆτ may not control the type one error rate under H0n even with
large samples.
Fortunately, the undesired property of the FRT with ˆτ goes away if we
replace the test statistic ˆτ with the studentized version t. Under H0n, we have
t
·∼N(0, C2)
where C2 ≤1 with equality holding if Yi(1) −Yi(0) = τ for all units i =
1, . . . , n. The FRT pretends that Yi(1) = Yi(0) = Yi for all i’s and generates
the permutation distribution
tπ
·∼N(0, 1)
where the variance equals 1 because the Science Table used by the FRT has
zero individual causal effects. Under H0n, because the true distribution of t
is more dispersed than the corresponding permutation distribution, the pfrt
based on t is asymptotically conservative.
8.2
Covariate-adjusted FRTs in the CRE
Extending the discussion in Section 8.1 to the case with covariates, Zhao and
Ding (2021a) recommend using the FRT with the studentized Lin (2013)’s
estimator:
tL =
ˆτL
p ˆVL
,
which is the robust t-statistic for the coefficient of Zi in the OLS fit of Yi on
(1, Zi, Xi, ZiXi). They show that the FRT with tL has multiple guarantees:
1.
pfrt is finite-sample exact under H0f;
2.
pfrt is asymptotically conservative under H0n;
3.
pfrt is asymptotically more powerful than the FRT with t when H0n
does not hold and the covariates are predictive to the outcomes;
4.
the above properties hold even when the linear outcome model is
misspecified.
Similarly, this is a feature of the studentized statistic tL. Zhao and Ding
(2021a) show that other covariate-adjusted FRTs reviewed in Section 6.2.1
may be either anti-conservative under H0n or less powerful than the FRT
with tL when H0n does not hold.
