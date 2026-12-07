# II Randomized experiments > Unification of the Fisherian and Neymanian Inferences in Randomized Experiments > A case study

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 150-151. Cite as [Ding/061_a_case_study.md p.N].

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

<!-- p.151 -->
8.6 Homework Problems
125
“control”. This is due to the small group sizes within these strata, causing
the asymptotic approximation inaccurate. Nevertheless, in these two scenar-
ios, the differences in the standard error are in the third digit. The p-values
from the Normal approximation and the FRT are close with the latter being
slightly larger in most cases. Based on the theory, the p-values based on the
FRT should be trusted since it has an additional guarantee of being finite-
sample exact under the sharp null hypothesis. This becomes important in this
example since the group sizes are quite small within strata.
Figure 8.2 compares the histograms of the randomization distributions of
the robust t-statistics with the asymptotic approximations. In the subgroup
analysis, we can observe discrepancies between the randomization distribu-
tions and N(0, 1); averaged over all class levels, the discrepancy becomes un-
noticeable. Overall, in this application, the p-values based on the Normal
approximation do not differ substantially from those based on the FRTs. Two
approaches yield coherent conclusions: the video with a physician telling the
benefits of iron supplements improved academic performance and the effect
was most significant among students in class 3; in contrast, the video with a
famous soccer player telling the benefits of the iron supplements did not have
any significant effect.
8.6
Homework Problems
8.1
Re-analyzing Angrist and Lavy (2009)’s data
This is the Fisherian counterpart of Problem 7.8. Report the pfrt’s from the
FRTs with studentized statistics.
8.2
Replication of Zhao and Ding (2021a)’s Figure 1
Zhao and Ding (2021a) use simulation to evaluate the finite-sample properties
of the pfrt’s from the FRTs with various test statistics. Based on their Figure
1, they recommend using the FRT with tL,S to analyze the SRE. Replicate
their Figure 1.
8.3
Recommended readings
Using the studentized statistics in permutation tests is not a new idea; see
Janssen (1997) and Chung and Romano (2013). Under the design-based frame-
work, Ding and Dasgupta (2017) and Wu and Ding (2021) made the recom-
mendation for multiarmed experiments, and Zhao and Ding (2021a) extended
the recommendation to covariate adjustment.
