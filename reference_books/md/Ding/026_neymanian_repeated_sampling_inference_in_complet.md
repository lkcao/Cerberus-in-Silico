# II Randomized experiments > Neymanian Repeated Sampling Inference in Completely Randomized Experiments

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 69-69. Cite as [Ding/026_neymanian_repeated_sampling_inference_in_complet.md p.N].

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
