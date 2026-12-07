# II Randomized experiments > Neymanian Repeated Sampling Inference in Completely Randomized Experiments > Finite population quantities

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 69-70. Cite as [Ding/027_finite_population_quantities.md p.N].

<!-- p.69 -->
4
Neymanian Repeated Sampling Inference
in Completely Randomized Experiments
In his seminal paper, Neyman (1923) not only proposed the notation of po-
tential outcomes but also derived rigorous mathematical results for making
inference for the average causal effect under a CRE. In contrast to Fisher’s
idea of calculating the p-value under the sharp null hypothesis, Neyman (1923)
proposed an unbiased point estimator and a conservative confidence interval
based on the sampling distribution of the point estimator. This chapter will
introduce Neyman (1923)’s fundamental results, which are very important for
understanding later chapters in Part II of this book.
4.1
Finite population quantities
Consider a CRE with n units, where n1 of them receive the treatment and
n0 of them receive the control. For unit i = 1, . . . , n, we have potential out-
comes Yi(1) and Yi(0), and individual effect τi = Yi(1) −Yi(0). The potential
outcomes have finite population means
¯Y (1) = n−1
n
X
i=1
Yi(1),
¯Y (0) = n−1
n
X
i=1
Yi(0),
variances1
S2(1) = (n−1)−1
n
X
i=1
{Yi(1)−¯Y (1)}2,
S2(0) = (n−1)−1
n
X
i=1
{Yi(0)−¯Y (0)}2,
and covariance
S(1, 0) = (n −1)−1
n
X
i=1
{Yi(1) −¯Y (1)}{Yi(0) −¯Y (0)}.
1Here the divisor n−1 makes the main theorems in this chapter more elegant. Changing
the divisor to n complicates the formulas but does not change the results fundamentally.
With large n, the difference is minor.
43

<!-- p.70 -->
44
4 Completely Randomized Experiment and Neymanian Inference
The individual effects have mean
τ = n−1
n
X
i=1
τi = ¯Y (1) −¯Y (0).
and variance
S2(τ) = (n −1)−1
n
X
i=1
(τi −τ)2.
We have the following relationship between the variances and covariance.
Lemma 4.1 2S(1, 0) = S2(1) + S2(0) −S2(τ).
Lemma 4.1 is a basic result and will be useful for later discussion. The
proof of Lemma 4.1 follows from elementary algebra. I leave it as Problem
4.1.
These fixed quantities are functions of the Science Table {Yi(1), Yi(0)}n
i=1.
We are interested in estimating the average causal effect τ based on the data
(Zi, Yi)n
i=1 from a CRE.
4.2
Neyman (1923)’s theorem
Based on the observed outcomes, we can calculate the sample means
ˆ¯Y (1) = n−1
1
n
X
i=1
ZiYi,
ˆ¯Y (0) = n−1
0
n
X
i=1
(1 −Zi)Yi,
the sample variances
ˆS2(1) = (n1−1)−1
n
X
i=1
Zi{Yi−ˆ¯Y (1)}2,
ˆS2(0) = (n0−1)−1
n
X
i=1
(1−Zi){Yi−ˆ¯Y (0)}2.
But there are no sample versions of S(1, 0) and S2(τ) because the potential
outcomes Yi(1) and Yi(0) are never jointly observed for each unit i. Neyman
(1923) proved the following theorem.
Theorem 4.1 Under a CRE,
1. the difference-in-means estimator ˆτ = ˆ¯Y (1) −ˆ¯Y (0) is unbiased
for τ:
E(ˆτ) = τ;
2. ˆτ has variance
var(ˆτ)
=
S2(1)
n1
+ S2(0)
n0
−S2(τ)
n
(4.1)
=
n0
n1nS2(1) + n1
n0nS2(0) + 2
nS(1, 0);
(4.2)
