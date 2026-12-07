# II Randomized experiments > Unification of the Fisherian and Neymanian Inferences in Randomized Experiments > General recommendations

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 148-150. Cite as [Ding/060_general_recommendations.md p.N].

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

<!-- p.149 -->
8.4 General recommendations
123
Neyman
Rosenbaum
Fisher
Lin
unstudentized
studentized classic
studentized robust
0
1
2
3
0
1
2
3
0
1
2
3
p−values under the weak null hypothesis
FIGURE 8.1: Histograms of pfrt under the weak null hypothesis

<!-- p.150 -->
124
8 Unification of Fisherian and Neymanian Inferences
recommend using the FRT with
tS =
ˆτS
p ˆVS
;
with additional covariates, they recommend using the FRT with
tL,S =
ˆτL,S
q
ˆVL,S
.
The analysis of ReM is trickier. Zhao and Ding (2021a) show that the FRT
with t does not have the dual guarantees in Section 8.1, but the FRT with tL
still has the guarantees in Section 8.2. This highlights the importance of both
covariate adjustment and studentization in ReM.
Similar results hold for the MPE. Without covariates, we recommend using
the FRT with the t-statistic for the intercept in the OLS fit of ˆτi on 1; with
covariates, we recommend using the FRT with the t-statistic for the intercept
in the OLS fit of ˆτi on 1 and ˆτX,i. Figure 7.2 in Chapter 7 are based on these
recommended FRTs.
Overall, the FRTs with studentized statistics are safer choices. When the
large-sample Normal approximations to the studentized statistics are accu-
rate, the pfrt’s are almost identical to the p-values based on Normal approxi-
mations. When the large-sample approximations are inaccurate, the FRTs at
least guarantee valid p-values under the strong null hypotheses. This is the
recommendation of this book.
8.5
A case study
Recall the SRE in Chong et al. (2016) analyzed in Chapter 5.4.2. I compare
the “soccer” arm versus the “control” arm and the “physician” arm versus
the “control” arm. We also compare the FRTs with and without using the
covariate indicating the baseline anemia status. We use their dataset to illus-
trate the FRTs in the CRE and SRE. The ten subgroup analyses within the
same class levels use the FRTs with t and tL for the CRE and the two overall
analyses averaging over all class levels use the FRTs with tS and tL,S for the
SRE.
Table 8.1 shows the point estimators, standard errors, the p-value based
on the Normal approximation of the robust t-statistics, and the p-value based
on the FRTs. In most strata, covariate adjustment decreases the standard
error since the baseline anemia status is predictive of the outcome. Table 8.1
also exhibits two exceptions: within class 2, covariate adjustment increases
the standard error when comparing “soccer” and “control”; in class 4, covari-
ate adjustment increases the standard error when comparing “physician” and
