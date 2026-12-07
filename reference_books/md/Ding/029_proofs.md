# II Randomized experiments > Neymanian Repeated Sampling Inference in Completely Randomized Experiments > Proofs

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 73-75. Cite as [Ding/029_proofs.md p.N].

<!-- p.73 -->
4.3 Proofs
47
(0, 1), {S2(1), S2(0), S(1, 0)} have limiting values, and
max
1≤i≤n{Yi(1) −¯Y (1)}2/n →0,
max
1≤i≤n{Yi(0) −¯Y (0)}2/n →0,
then
ˆτ −τ
p
var(ˆτ)
→N(0, 1)
in distribution, and
ˆS2(1) →S2(1),
ˆS2(0) →S2(0)
in probability.
The proof of Theorem 4.2 is technical and beyond the scope of this book. It
ensures that the sampling distribution of ˆτ can be approximated by a Normal
distribution with a large sample size and some regularity conditions. More-
over, it ensures that the sample variances of the outcomes are consistent for
the population variances, which further ensures that the probability limit of
Neyman (1923)’s variance estimator is larger than the true variance of ˆτ. This
justifies a conservative large-sample confidence interval for τ:
ˆτ ± z1−α/2
p
ˆV ,
where z1−α/2 is the 1 −α/2 upper quantile of the standard Normal random
variable. It is the same as the confidence interval for the standard two-sample
problem asymptotically (see Chapter A.4.1). This confidence interval covers
τ with probability at least as large as 1 −α when the sample size is large
enough. By duality, the confidence interval implies a test for
H0n : τ = 0,
which is called the weak null hypothesis.
Due to the fundamental problem of missing one potential outcome, we can
at most obtain a conservative variance estimator. In statistics, the definition
of the confidence interval allows for over coverage and thus conservativeness
in variance estimation (see Chapter A.2). Conservativeness is not a big prob-
lem if underreporting the treatment effect is not a big problem in practice.
Sometimes, it can be problematic if the outcomes measure the side effects of
a treatment. In medical experiments, underreporting the side effects of a new
drug can have severe consequences on patients’ health.
4.3
Proofs
In this section, I will prove Theorem 4.1.

<!-- p.74 -->
48
4 Completely Randomized Experiment and Neymanian Inference
First, the unbiasedness of ˆτ follows from the representation
ˆτ
=
n−1
1
n
X
i=1
ZiYi −n−1
0
n
X
i=1
(1 −Zi)Yi
=
n−1
1
n
X
i=1
ZiYi(1) −n−1
0
n
X
i=1
(1 −Zi)Yi(0)
and the linearity of the expectation:
E(ˆτ)
=
E
(
n−1
1
n
X
i=1
ZiYi(1) −n−1
0
n
X
i=1
(1 −Zi)Yi(0)
)
=
n−1
1
n
X
i=1
E(Zi)Yi(1) −n−1
0
n
X
i=1
E(1 −Zi)Yi(0)
=
n−1
1
n
X
i=1
n1
n Yi(1) −n−1
0
n
X
i=1
n0
n Yi(0)
=
n−1
n
X
i=1
Yi(1) −n−1
n
X
i=1
Yi(0)
=
τ.
Second, we can further write ˆτ as
ˆτ
=
n
X
i=1
Zi
Yi(1)
n1
+ Yi(0)
n0

−n−1
0
n
X
i=1
Yi(0).
The variance of ˆτ follows from Lemma C.2 of simple random sampling:
var(ˆτ)
=
n1n0
n(n −1)
n
X
i=1
Yi(1)
n1
+ Yi(0)
n0
−
¯Y (1)
n1
−
¯Y (0)
n0
2
=
n1n0
n(n −1)
"
1
n2
1
n
X
i=1
{Yi(1) −¯Y (1)}2 + 1
n2
0
n
X
i=1
{Yi(0) −¯Y (0)}2
+
2
n1n0
n
X
i=1
{Yi(1) −¯Y (1)}{Yi(0) −¯Y (0)}
#
=
n0
n1nS2(1) + n1
n0nS2(0) + 2
nS(1, 0).
From Lemma 4.1, we can also write the variance as
var(ˆτ)
=
n0
n1nS2(1) + n1
n0nS2(0) + 1
n{S2(1) + S2(0) −S2(τ)}
=
S2(1)
n1
+ S2(0)
n0
−S2(τ)
n
.

<!-- p.75 -->
4.5 Regression analysis of the CRE
49
Third, because the treatment group is a simple random sample of size n1
from the n units, Lemma C.3 ensures that the sample variance of Yi(1)’s is
unbiased for its population variance:
E{ ˆS2(1)} = S2(1).
Similarly, E{ ˆS2(0)} = S2(0). Therefore, ˆV is unbiased for the first two terms
in (4.1).
4.4
Regression analysis of the CRE
Practitioners often use regression-based inference for the average causal effect
τ. A standard approach is to run the ordinary least squares (OLS) of the
outcomes on the treatment indicators with an intercept
(ˆα, ˆβ) = arg min
(a,b)
n
X
i=1
(Yi −a −bZi)2,
and use the coefficient of the treatment ˆβ as the estimator for the average
causal effect. We can show the coefficient ˆβ equals the difference in means:
ˆβ = ˆτ.
(4.3)
However, the usual variance estimator from the OLS (see (B.4) in Chapter
B), e.g., the output from the lm function of R, equals
ˆVols
=
n (n1 −1)
(n −2)n1n0
ˆS2(1) + n (n0 −1)
(n −2)n1n0
ˆS2(0)
(4.4)
≈
ˆS2(1)
n0
+
ˆS2(0)
n1
,
where the approximation holds with large n1 and n0. It differs from ˆV even
with large n1 and n0.
Fortunately, the Eicker–Huber–White (EHW) robust variance estimator
(see (B.3) in Chapter B) is close to ˆV :
ˆVehw
=
ˆS2(1)
n1
n1 −1
n1
+
ˆS2(0)
n0
n0 −1
n0
(4.5)
≈
ˆS2(1)
n1
+
ˆS2(0)
n0
where the approximation holds with large n1 and n0. It is almost identical to
ˆV . Moreover, the so-called HC2 variant of the EHW robust variance estimator
is identical to ˆV . The hccm function in the car package returns the EHW robust
variance estimator as well as its HC2 variant.
Problem 4.3 provides more technical details for (4.3)–(4.5).
