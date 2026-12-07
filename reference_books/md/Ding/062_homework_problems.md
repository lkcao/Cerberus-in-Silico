# II Randomized experiments > Unification of the Fisherian and Neymanian Inferences in Randomized Experiments > Homework Problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 151-155. Cite as [Ding/062_homework_problems.md p.N].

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

<!-- p.152 -->
126
8 Unification of Fisherian and Neymanian Inferences
TABLE 8.1: Re-analyzing Chong et al. (2016)’s data. “N” corresponds to the
unadjusted estimators and tests due to Neyman (1923), and “L” corresponds
to the covariate-adjusted estimators and tests due to Lin (2013).
(a) soccer versus control
est
s.e.
pNormal
pfrt
class 1
N
0.051
0.502
0.919
0.924
L
0.050
0.489
0.919
0.929
class 2
N
-0.158
0.451
0.726
0.722
L
-0.176
0.452
0.698
0.700
class 3
N
0.005
0.403
0.990
0.989
L
-0.096
0.385
0.803
0.806
class 4
N
-0.492
0.447
0.271
0.288
L
-0.511
0.447
0.253
0.283
class 5
N
0.390
0.369
0.291
0.314
L
0.443
0.318
0.164
0.186
all
N
-0.051
0.204
0.802
0.800
L
-0.074
0.200
0.712
0.712
(b) physician versus control
est
s.e.
pNormal
pfrt
class 1
N
0.567
0.426
0.183
0.192
L
0.588
0.418
0.160
0.174
class 2
N
0.193
0.438
0.659
0.666
L
0.265
0.409
0.517
0.523
class 3
N
1.305
0.494
0.008
0.012
L
1.501
0.462
0.001
0.003
class 4
N
-0.273
0.413
0.508
0.515
L
-0.313
0.417
0.454
0.462
class 5
N
-0.050
0.379
0.895
0.912
L
-0.067
0.279
0.811
0.816
all
N
0.406
0.202
0.045
0.047
L
0.463
0.190
0.015
0.017

<!-- p.153 -->
8.6 Homework Problems
127
1
2
3
4
5
all
Lin
Neyman
−4
0
4
−4
0
4
−4
0
4
−4
0
4
−4
0
4
−4
0
4
0.0
0.1
0.2
0.3
0.4
0.0
0.1
0.2
0.3
0.4
(a) soccer versus control
1
2
3
4
5
all
Lin
Neyman
−8
−4
0
4
−8
−4
0
4
−8
−4
0
4
−8
−4
0
4
−8
−4
0
4
−8
−4
0
4
0.0
0.1
0.2
0.3
0.4
0.0
0.1
0.2
0.3
0.4
(b) physician versus control
FIGURE 8.2: Re-analyzing Chong et al. (2016)’s data: randomization distributions with 5 × 104 Monte Carlo draws and the
N(0, 1) approximations

<!-- p.154 -->

<!-- p.155 -->
9
Bridging Finite and Super Population
Causal Inference
We have focused on the finite population perspective in randomized exper-
iments. It treats all the potential outcomes as fixed numbers. Even if the
potential outcomes are random variables, we can condition on them under the
finite population perspective. The advantages of this perspective are
1.
it focuses on the design of the experiments;
2.
it requires minimal assumptions on the data-generating process of
the outcomes.
However, it is often criticized for having only internal validity but not neces-
sarily external validity, with informal definitions below.
Definition 9.1 (internal validity) The statistical analysis is valid for the
study samples at hand.
Definition 9.2 (external validity) The statistical analysis is valid for a
broader population beyond the study samples.
Obviously, all experimenters want not only the internal validity but also
the external validity of their experiments. Since all statistical properties are
conditional on the potential outcomes for the units we have, the results are
only about the observed units under the finite population perspective. Then a
natural question arises: do the finite population results generalize to a bigger
population?
This is a fair critique of the finite population framework conditional on
the potential outcomes. However, this can be a philosophical question. What
we observed is a finite population, so any experimental design and analysis
directly give us information about this finite population. Randomization only
ensures internal validity given the potential outcomes of these units. The ex-
ternal validity of the results depends on the sampling process of the units.
If the finite population is a representative sample of a larger population we
are interested in, then of course the experimental results also have external
validity. Otherwise, the results based on randomization inference may not
generalize. To rigorously discuss this issue, we need to have a framework with
two levels of randomness, one due to the sampling process of the units and
129
