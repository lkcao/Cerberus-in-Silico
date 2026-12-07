# II Randomized experiments > Matched-Pairs Experiment > Homework Problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 141-145. Cite as [Ding/055_homework_problems.md p.N].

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

<!-- p.142 -->
116
7 Matched-Pairs Experiment
7.3
Variance estimators via OLS
Prove Propositions 7.1 and 7.2.
7.4
Point and variance estimator with binary outcome
This problem extends Example 7.5 to Neymanian inference.
Express ˆτ and ˆV in terms of the counts in Table 7.1.
7.5
Minimum sample size for the FRT
Extend the discussion in Section 7.6. Consider an experiment with 2n units,
with n units receiving the treatment and n units receiving the control, and
test the sharp null hypothesis at level 0.001. What is the minimum value of
n for an MPE so that the smallest p-value does not exceed than 0.001, and
what is the corresponding minimum value of n for a CRE?
7.6
Re-analyzing Darwin’s data
Chapter 7.5.1 analyzed Darwin’s data using the FRT based on the test statistic
ˆτ.
Re-analyze this dataset using the FRT with the Wilcoxon sign-rank statis-
tic.
Re-analyze this dataset based on the Neymanian inference: report the un-
biased point estimator, conservative variance estimator, and 95% confidence
interval.
7.7
Re-analyzing children’s television workshop experiment data
Chapter 7.5.2 analyzed the data from based on Neymanian inference.
Re-analyze this dataset using the FRT with different test statistics.
Re-analyze this dataset using the FRT with covariate adjustment.
7.8
Re-analyzing Angrist and Lavy (2009)’s data
The original analysis of Angrist and Lavy (2009)’ was quite complicated. For
this problem, please focus only on Table A1 of the original paper and view
the schools as the experimental units. Angrist and Lavy (2009) essentially
conducted an MPE on the schools. Dropping pair 6 and all the pairs with
noncompliance results in 14 complete pairs, with data shown below and also
in AL2009.csv:
pair z
pr99
pr00
pr01
pr02
1
1 0 0.046
0.000
0.091
0.185
2
1 1 0.036
0.051
0.000
0.047
3
2 0 0.054
0.094
0.184
0.034
4
2 1 0.050
0.108
0.110
0.095
5
3 0 0.114
0.000
0.056
0.075
6
3 1 0.098
0.054
0.030
0.068

<!-- p.143 -->
7.8 Homework Problems
117
7
4 0 0.148
0.162
0.082
0.075
8
4 1 0.134
0.390
0.339
0.458
9
5 0 0.152
0.105
0.083
0.129
10
5 1 0.145
0.077
0.579
0.167
11
6 0 0.188
0.214
0.375
0.545
12
6 1 0.179
0.165
0.483
0.444
13
7 0 0.193
0.771
0.328
0.583
14
7 1 0.189
0.186
0.168
0.368
15
8 0 0.197
0.350
0.000
0.383
16
8 1 0.200
0.071
0.667
0.429
17
9 0 0.213
0.176
0.164
0.172
18
9 1 0.209
0.165
0.092
0.151
19
10 0 0.211
0.667
0.250
0.617
20
10 1 0.219
0.250
0.500
0.350
21
11 0 0.219
0.153
0.185
0.219
22
11 1 0.224
0.363
0.372
0.342
23
12 0 0.255
0.226
0.213
0.327
24
12 1 0.257
0.098
0.107
0.095
25
13 0 0.261
0.071
0.000
NA
26
13 1 0.263
0.441
0.448
0.435
27
14 0 0.286
0.161
0.126
0.181
28
14 1 0.285
0.389
0.353
0.309
The outcomes are the Bagrut passing rates in the years 2001 and 2002, with the
Bagrut passing rates in 1999 and 2000 as pretreatment covariates. Re-analyze
the data based on the Neymanian inference with and without covariates. In
particular, how do you deal with the missing outcome in pair 25?
7.9
Variance estimation in the general matched experiment
This problem contains more details for Section 7.7.
First, prove Theorem 7.1 for the general matched experiment. Second,
prove Theorem 7.3.
Remark: For the second part, we can first verify that ˆτi −ˆτw has mean
τi −τw and variance
var(ˆτi −ˆτw) = var(ˆτw) + (1 −2wi)var(ˆτi).
7.10
Recommended readings
Greevy et al. (2004) provided an algorithm to form matched pairs based on
covariates. Imai (2008b) discussed the estimation of the average causal effect
without covariates, and Fogarty (2018b) discussed covariate adjustment in
MPEs.

<!-- p.144 -->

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
