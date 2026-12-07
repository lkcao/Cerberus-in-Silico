# II Randomized experiments > Unification of the Fisherian and Neymanian Inferences in Randomized Experiments > Covariate-adjusted FRTs in the CRE

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 147-148. Cite as [Ding/058_covariate_adjusted_frts_in_the_cre.md p.N].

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

<!-- p.148 -->
122
8 Unification of Fisherian and Neymanian Inferences
8.3
A simulation study
Now I use simulation to evaluate the finite-sample properties of the pfrt’s
under the weak null hypothesis. I will use the following twelve test statistics.
1.
The first three test statistics are from the OLS implementation of
Neyman (1923), including the coefficient of the treatment, the t-
statistic based on the classic standard error, and the t-statistic based
on the EHW standard error.
2.
The next three test statistics are based on the pseudo-outcome
strategy in Definition 6.2, advocated by Rosenbaum (2002a). We
first residualize the outcomes by regressing Yi on (1, Xi), and then
obtain the three test statistics similar to the first three.
3.
The next three test statistics are based on the OLS implementation
of Fisher (1925), as discussed in Chapter 6.2.2.
4.
The final three test statistics are based on the OLS implementation
of Lin (2013), as discussed in Chapter 6.2.2.
Consider a finite population of n = 100 units subjected to a CRE of
size (n1, n0) = (20, 80). For each i, we draw a univariate covariate Xi
from Unif(−1, 1) and generate potential outcomes as Yi(1) ∼N(X3
i , 1) and
Yi(0) ∼N(−X3
i , 0.52). Center the Yi(1)’s and Yi(0)’s to ensure τ = 0. Fix
{Yi(1), Yi(0), Xi}n
i=1 in simulation. We draw a random permutation of n1 1’s
and n0 0’s to obtain the observed outcomes and conduct FRTs. The procedure
is repeated 500 times, with the p-values approximated by 500 independent
permutations of the treatment vector in each replication.
Figure 8.1 shows the p-values under the weak null hypothesis. The four
robust t-statistics, as shown in the last row, are the only ones that preserve the
correct type one error rates. In fact, they are conservative, which is coherent
with the theory. All the other eight statistics yield type one error rates greater
than the nominal levels and are thus not proper for testing the weak null
hypothesis.
8.4
General recommendations
The recommendations for the SRE parallel those for the CRE if both the
strong and weak null hypotheses are of interest. Recall the estimators in
Chapters 5 and 6.2.4. Without additional covariates, Zhao and Ding (2021a)
