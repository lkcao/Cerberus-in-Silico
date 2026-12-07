# II Randomized experiments > Neymanian Repeated Sampling Inference in Completely Randomized Experiments > Homework Problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 81-85. Cite as [Ding/032_homework_problems.md p.N].

<!-- p.81 -->
4.6 Homework Problems
55
Practitioners often use OLS to estimate the average causal effect which
also gives a standard error.
> olsfit = lm(y ~ z)
> summary(olsfit)$coef[2, 1: 2]
Estimate
Std. Error
1794.3431
632.8536
However, the above standard error seems too small compared to the one based
on Theorem 4.1. This can be solved by using the EHW robust standard error.
> library(car)
> sqrt(hccm(olsfit )[2, 2])
[1]
672.6823
> sqrt(hccm(olsfit , type = "hc0")[2, 2])
[1]
669.3155
> sqrt(hccm(olsfit , type = "hc2")[2, 2])
[1]
670.9967
4.6
Homework Problems
4.1
Proof of Lemma 4.1
Prove Lemma 4.1.
4.2
Alternative proof of Theorem 4.1
Under a CRE, calculate
var{ ˆ¯Y (1)},
var{ ˆ¯Y (0)},
cov{ ˆ¯Y (1), ˆ¯Y (0)}
and use these formulas to calculate var(ˆτ).
Remark: Use the results in Chapter C.
4.3
Neymanian inference and OLS
Prove (4.3)–(4.5). Moreover, prove that the HC2 variant of the EHW robust
variance estimator recovers ˆV exactly.
Remark: Chapter B reviews some important technical results about OLS.
4.4
Treatment effect heterogeneity
Show that S2(τ) = 0 implies that S2(1) = S2(0). Given a counterexample
with S2(1) = S2(0) but S2(τ) ̸= 0.
Show that S2(1) < S2(0) implies that
S(Y (0), τ) = (n −1)−1
n
X
i=1
{Yi(0) −¯Y (0)}(τi −τ) < 0.

<!-- p.82 -->
56
4 Completely Randomized Experiment and Neymanian Inference
Give a counterexample with S2(1) > S2(0) but S(Y (0), τ) < 0.
Remark: The first result states that no treatment effect heterogeneity im-
plies equal variances in the treated and control potential outcomes. But the
converse is not true. The second result states that if the treated potential
outcome has a smaller variance than the control potential outcome, then the
individual treatment effect is negatively correlated with the control potential
outcome. But the converse is not true. Gerber and Green (2012, page 293)
and Ding et al. (2019, Appendix B.3) gave related discussions.
4.5
A better bound of the variance formula
Neyman (1923)’s conservative variance estimator essentially uses the following
upper bound on the true variance:
var(bτ) = S2(1)
n1
+ S2(0)
n0
−S2(τ)
n
≤S2(1)
n1
+ S2(0)
n0
,
which uses the trivial fact that S2(τ) ≥0. Show the following upper bound
var(bτ) ≤1
n
rn0
n1
S(1) +
rn1
n0
S(0)
2
.
(4.6)
When does the equality in (4.6) hold?
The upper bound (4.6) motivates another conservative variance estimator
ˆV ′ = 1
n
rn0
n1
ˆS(1) +
rn1
n0
ˆS(0)
2
.
Section 4.5.1 used ˆV in the simulation. Repeat the simulation with an addi-
tional comparison with the variance estimator ˆV ′ and the associated confi-
dence interval.
Remark: You may find Section A.1.4 useful for the proof. The upper bound
(4.6) can be further improved. Aronow et al. (2014) derived the sharp upper
bound for var(bτ) using the Frechet–Hoeffding inequality. Those improvements
are rarely used in practice mainly for two reasons. First, they are more com-
plicated than ˆV which can be conveniently implemented by OLS. Second,
the confidence interval based on ˆV also works under other formulations, for
example, under a true linear model of the outcome on the treatment, but
those improvements do not. Although they are theoretically interesting, those
improvements have little practical impact.
4.6
Vector version of Neyman (1923)
The classic result of Neyman (1923) is about a scalar outcome. It is common
to have multiple outcomes in practice. Therefore, we now extend the potential
outcomes to vectors. We consider the average causal effect on a vector outcome

<!-- p.83 -->
4.6 Homework Problems
57
V ∈RK:
τV = 1
n
n
X
i=1
{Vi(1) −Vi(0)} ,
where Vi(1) and Vi(0) are the potential outcomes of V for unit i. The Neyman-
type estimator for τV is the difference between the sample mean vectors of
the observed outcomes under treatment and control:
bτV = ¯V1 −¯V0 = 1
n1
n
X
i=1
ZiVi −1
n0
n
X
i=1
(1 −Zi)Vi.
Consider a CRE. Show that bτV is unbiased for τV . Find the covariance
matrix of bτV . Find a (possibly conservative) estimator for the variance.
4.7
Inference in the BRE
In this book, I use the following definition for the BRE.
Definition 4.1 (BRE) The treatment indicators Zi’s are IID Bernoulli(π)
with n1 = Pn
i=1 Zi receiving the treatment and n0 = Pn
i=1(1 −Zi) receiving
the control, respectively.
First, we can use the FRT to analyze the BRE. How do we test H0f in
the BRE? Can we use the same FRT procedure as in the CRE if the actual
experiment is the BRE? If yes, give a justification; if no, explain why.
Second, we can obtain point estimators for τ and find the associated vari-
ance estimators, as Neyman (1923) did for the CRE.
1.
Is ˆτ unbiased for τ? Is it consistent?
2.
Find an unbiased estimator for τ.
3.
Compare the variance of the above unbiased estimator and the
asymptotic variance of ˆτ.
Remark: Under the BRE, the estimator ˆτ does not have finite variance but
the variance of its asymptotic distribution is finite.
4.8
Recommended reading
Ding (2016) compared the Fisherian approach and Neymanian approach to
analyzing the CRE.

<!-- p.84 -->

<!-- p.85 -->
5
Stratification and Post-Stratification in
Randomized Experiments
Block what you can and randomize what you cannot.
— Box et al. (1978, page 103)
This is the second most famous quote from George Box1. This chapter will
explain its meaning.
5.1
Stratification
A CRE may generate an undesired treatment allocation by chance. Let us
start with a CRE with a discrete covariate Xi ∈{1, . . . , K}, and define n[k] =
#{i : Xi = k} and π[k] = n[k]/n as the number and proportion of units in
stratum k (k = 1, . . . , K). A CRE assigns n1 units to the treatment group
and n0 units to the control group, which results in
n[k]1 = #{i : Xi = k, Zi = 1},
n[k]0 = #{i : Xi = k, Zi = 0}
units in the treatment and control groups, respectively, within stratum k. With
positive probability, n[k]1 or n[k]0 is zero for some k, that is, it is possible that
some strata only have treated or control units. Even if none of the n[k]1’s or
n[k]0’s are zero, with high probability
n[k]1
n1
−n[k]0
n0
̸= 0,
(5.1)
and the magnitude can be quite large. So the proportions of units in stratum
k are different across the treatment and control groups although on average
their difference is zero (see Problem 5.1):
E
n[k]1
n1
−n[k]0
n0

= 0.
(5.2)
1His most famous quote is “all models are wrong but some are useful” (Box, 1979, page
202).
59
