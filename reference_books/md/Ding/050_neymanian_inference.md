# II Randomized experiments > Matched-Pairs Experiment > Neymanian inference

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 129-131. Cite as [Ding/050_neymanian_inference.md p.N].

<!-- p.129 -->
7.3 Neymanian inference
103
TABLE 7.1: Counts of four types of pairs
control outcome 1
control outcome 0
treated outcome 1
m11
m10
treated outcome 0
m01
m00
in distribution.
Example 7.5 (McNemar’s statistic for a binary outcome) If the out-
come is binary, we can summarize the observed data from the MPE in a more
compact way. Given a pair, the treated outcome can be either 1 or 0 and the
control outcome can be either 1 or 0, yielding a two-by-two table as in Table
7.1.
Under H0f, the numbers of concordant pairs m11 and m00 are fixed, and
m10 + m01 is also fixed. So the only random component is m10 which has
distribution
m10 ∼Binomial(m10 + m01, 1/2).
This implies an exact test based on the Binomial distribution. The R function
mcnemar.test gives an asymptotic test based on the Normal approximation of
the Binomial distribution:
m10 −(m10 + m01)/2
p
(m10 + m01)/4
=
m10 −m01
√m10 + m01
→N(0, 1)
in distribution. Both the exact FRT and the asymptotic test do not depend on
m11 or m00. Only the numbers of discordant pairs matter in these tests.
7.3
Neymanian inference
The average causal effect within pair i is
τi = 1
2 {Yi1(1) + Yi2(1) −Yi1(0) −Yi2(0)} ,
and the average causal effect for all units is
τ = n−1
n
X
i=1
τi = (2n)−1
n
X
i=1
2
X
j=1
{Yij(1) −Yij(0)}.
It is intuitive that ˆτi is unbiased for τi, so ˆτ is unbiased for τ. We can also
calculate the variance of ˆτ. I relegate the exact formula to Problem 7.1 because
the MPE is just a special case of the SRE.
However, we cannot follow the strategy under the SRE to estimate the

<!-- p.130 -->
104
7 Matched-Pairs Experiment
variance of ˆτ under the MPE. The within-pair sample variances of the out-
comes are not well defined because, within each pair, we have only one treated
and one control unit. The data do not allow us to estimate the variance of ˆτi
within pair i.
Is it possible to estimate the variance of ˆτ in the MPE? Let us forget about
the MPE and change the perspective to the classic IID sampling. If the ˆτi’s
are IID with mean µ and σ2, then the variance of ˆτ = n−1 Pn
i=1 ˆτi is σ2/n.
An unbiased estimator for σ2 is the sample variance (n −1)−1 Pn
i=1(ˆτi −ˆτ)2,
so an unbiased estimator for var(ˆτ) is
ˆV = {n(n −1)}−1
n
X
i=1
(ˆτi −ˆτ)2.
(7.2)
The discussion also extends to the independent but not IID setting; see Prob-
lem A.1 in Chapter A. The above discussion seems a digression from the MPE
which has completely different statistical assumptions. But at least it moti-
vates a variance estimator ˆV , which uses the between-pair variance of ˆτi to
estimate the variance of ˆτ. Of course, it is derived under different assumptions.
Does it also work for the MPE? Theorem 7.1 below is a positive result.
Theorem 7.1 Under the MPE, ˆV defined in (7.2) is a conservative estimator
for the true variance of ˆτ:
E( ˆV ) −var(ˆτ) = {n(n −1)}−1
n
X
i=1
(τi −τ)2 ≥0.
If the τi’s are constant across pairs, then E( ˆV ) = var(ˆτ).
Theorem 7.1 states that under the MPE, ˆV is a conservative variance
estimator in general and becomes unbiased if the average causal effects are
constant across pairs. It is somewhat surprising because ˆV depends on the
between-pair variance of the ˆτi’s whereas var(ˆτ) depends on the within-pair
variance of each of ˆτi. The proof below might provide some insights into this
surprising result.
Proof of Theorem 7.1: Recall the basic algebraic fact that Pn
i=1(ai −¯a)2 =
Pn
i=1 a2
i −n¯a2 which parallels the fact that var(W) = E(W 2) −(EW)2 for a

<!-- p.131 -->
7.4 Covariate adjustment
105
random variable W. Use it in the following steps 2 and 5, we have
n(n −1)E( ˆV )
=
E
( n
X
i=1
(ˆτi −ˆτ)2
)
=
E
 n
X
i=1
ˆτ 2
i −nˆτ 2
!
=
n
X
i=1
{var(ˆτi) + τ 2
i } −n{var(ˆτ) + τ 2}
=
n
X
i=1
var(ˆτi) −nvar(ˆτ) +
n
X
i=1
τ 2
i −nτ 2
=
n2var(ˆτ) −nvar(ˆτ) +
n
X
i=1
(τi −τ)2.
Therefore,
E( ˆV ) = var(ˆτ) + {n(n −1)}−1
n
X
i=1
(τi −τ)2 ≥var(ˆτ).
□
Similar to the discussions for other experiments, the Neymanian approach
relies on the large-sample approximation:
ˆτ −τ
p
var(ˆτ)
→N(0, 1)
in distribution if n →∞and some regularity conditions hold. Due to the
over-estimation of the variance, the Wald-type confidence interval
ˆτ ± z1−α/2
p
ˆV
covers τ with probability at least 1 −α.
Both the point estimator ˆτ and the variance estimator ˆV can be conve-
niently obtained by OLS, as shown in the proposition below.
Proposition 7.1 ˆτ and ˆV are identical to the coefficient and variance es-
timator of the intercept from the OLS fit of the vector (ˆτ1, . . . , ˆτn)T on the
intercept only.
I leave the proof of Proposition 7.1 as Problem 7.3.
7.4
Covariate adjustment
Although we have matched on covariates in the design stage, it is possible that
the matching is not perfect (Xi1 ̸= Xi2) and sometimes we have additional
