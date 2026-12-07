# II Randomized experiments > The Completely Randomized Experiment and the Fisher Randomization Test > Homework Problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 66-69. Cite as [Ding/025_homework_problems.md p.N].

<!-- p.66 -->
40
3 Completely Randomized Experiment and FRT
where pr′ is average over the distribution of Z′ conditional on data. I will
discuss other experiments in the subsequent chapters and I want to emphasize
that the FRT works beyond the specific experiments discussed in this book.
The FRT works with any test statistic. However, this does not answer the
practical question of how to choose a test statistic in the data analysis. If
the goal is to find surprises with respect to the sharp null hypothesis, it is
desirable to choose a test statistic that yields high power under alternative
hypotheses. In general, no test statistic can dominate others in terms of power
because power depends on the alternative hypothesis. The four test statistics
in Section 3.3 are motivated by different alternative hypotheses. For instance,
ˆτ and t are motivated by an alternative hypothesis with a nonzero average
treatment effect; W is motivated by an alternative hypothesis with a constant
causal effect with heavy-tailed outcomes. Specifying a working alternative
hypothesis is often helpful for constructing a test statistic although it does
not have to be precise to guarantee the validity of the FRT. Problems 3.6 and
3.7 illustrate the idea of using a working alternative hypothesis or statistical
model to construct test statistics.
3.7
Homework Problems
3.1
Exactness of pfrt
Prove (3.3).
3.2
Monte Carlo error of ˆpfrt
Given data, pfrt is a fixed number while its Monte Carlo estimator ˆpfrt in
(3.4) is random. Show that
Emc(ˆpfrt) = pfrt
and
varmc(ˆpfrt) ≤1
4R,
where the subscript “mc” signifies the randomness due to Monte Carlo, that
is, ˆpfrt is random because zr’s are R independent random draws from all
possible values of Z.
Remark: pfrt is random because Z is random. But in this problem, we
condition on data, so pfrt becomes a fixed number. ˆpfrt is random because the
zr’s are random permutations of Z. Problem 3.2 shows that ˆpfrt is unbiased
for pfrt over the Monte Carlo randomness and gives an upper bound on the
variance of ˆpfrt. Luo et al. (2021, Theorem 2) gives a more delicate bound on
the Monte Carlo error.

<!-- p.67 -->
3.7 Homework Problems
41
3.3
A finite-sample valid Monte Carlo approximation of pfrt
Although ˆpfrt is unbiased for pfrt by the result in Problem 3.2, it may not
be a valid p-value in the sense that pr(ˆpfrt ≤u) ≤u for all u ∈(0, 1) due
to Monte Carlo error with a finite R. The following modified Monte Carlo
approximation is always a finite-sample valid p-value. Phipson and Smyth
(2010) pointed out this trick in the permutation test.
Define
˜pfrt = 1 + PR
r=1 I{T(zr, Y ) ≥T(Z, Y )}
1 + R
where the zr’s the R random permutations of Z. Show that with an arbitrary
R, the Monte Carlo approximation ˜pfrt is always a finite-sample valid p-value
in the sense that pr(˜pfrt ≤u) ≤u for all u ∈(0, 1).
Remark: You can use the following two basic probability results to prove
the claim in Problem 3.3.
Lemma 3.1 For two Binomial random variables X1 ∼Binomial(R, p1) and
X2 ∼Binomial(R, p2) with p1 ≥p2, we have pr(X1 ≤x) ≤pr(X2 ≤x) for
all x.
Lemma 3.2 If p ∼Uniform(0, 1) and X | p ∼Binomial(R, p), then,
marginally, X is a uniform random variable over {0, 1, . . . , R}.
3.4
Fisher’s exact test
Consider a CRE with a binary outcome, with data summarized in the following
two-by-two table:
Y = 1
Y = 0
total
Z = 1
n11
n10
n1
Z = 0
n01
n00
n0
Under H0f, show that any test statistic T(n11, n10, n01, n00) is a function of
n11 and other non-random fixed constants, and the exact distribution of n11 is
Hypergeometric. Specify the parameters for the Hypergeometric distribution.
Remark: Barnard (1947) and Ding and Dasgupta (2016) pointed out the
equivalence of Fisher’s exact test (reviewed in Section A.3.1) and the FRT
under a CRE with a binary outcome.
3.5
More details for lady tasting tea
Recall the example in Section 3.5.2. Calculate pr(X = k) for k = 0, 1, 2, 3, 4.
3.6
Covariate-adjusted FRT
This problem gives more details for Section 3.6.2.
Section 3.4 re-analyzed the LaLonde experimental data using the FRT with
four test statistics. With additional covariates, the FRT can be more general

<!-- p.68 -->
42
3 Completely Randomized Experiment and FRT
with at least the following two additional strategies. Assume all potential
outcomes and covariates are fixed numbers.
First, we can use test statistics based on residuals from the linear regres-
sion. Run a linear regression of the outcomes on the covariates, and obtain
the residuals (i.e., view the residuals as the “pseudo outcomes”). Then define
the four test statistics based on the residuals. Conduct the FRT using these
four new test statistics. Report the corresponding p-values.
Second, we can define the test statistic as the coefficient in the linear
regression of the outcomes on the treatment and covariates. Conduct the FRT
using this test statistic. Report the corresponding p-value.
Why are the five p-values from the above two strategies finite-sample ex-
act? Justify them.
3.7
FRT with a generalized linear model
Use the same dataset as Problem 3.6 but change the outcome to a binary
indicator for whether re78 is positive or not. Run logistic regression of the
outcome on the treatment and covariates. Is the coefficient of the treatment
significant and what is the p-value? Calculate the p-value from the FRT using
the coefficient of the treatment as the test statistic.
3.8
An algebraic detail
Verify (3.7).
3.9
Recommended reading
Bind and Rubin (2020) is a recent paper advocating the use of p-values as well
as the display of the corresponding randomization distributions in analyzing
complex experiments.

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
