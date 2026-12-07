# II Randomized experiments > Stratification and Post-Stratification in Randomized Experiments > Homework Problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 102-107. Cite as [Ding/039_homework_problems.md p.N].

<!-- p.102 -->
76
5 Stratification and Post-Stratification
studies, we observe diminishing marginal returns of increasing K. Anecdotally,
K = 5 often suffices for efficiency gain (the magic number 5 will appear again
in Chapter 11). Some experimenter prefers the most extreme version of the
SRE with K = n/2. This results in the matched-pairs experiment, which will
be discussed in Chapter 7 later.
Some experiments have multidimensional continuous covariates. Can the
SRE still be used? If we have a pilot study, we can build a model for the
potential outcome Y (0) given those covariates, and then we can choose X as
a discretized version of the predictor ˆY (0). In general, if we do not have such
a pilot study or we do not want to make ad hoc discretizations, we can use
a more general strategy called rerandomization, which will be the topic for
Chapter 6.
5.6
Homework Problems
5.1
Covariate balance in the CRE
Under the CRE, prove (5.2).
5.2
Consequence of the constant propensity score
Prove (5.3).
5.3
Consquence of constant individual causal effects
Assume that the individual causal effects are constant τi = τ for all i =
1, . . . , n. Consider the following class of weighted estimator for τ:
ˆτw =
K
X
k=1
w[k]ˆτ[k],
where the weights w[k]’s are non-negative for all k.
Find the condition on the w[k]’s such that ˆτw is unbiased for τ. Among
all unbiased estimators, find the weights that give the ˆτw with the minimum
variance.
5.4
Compare the CRE and SRE
Prove (5.4).
5.5
From the CRE to the SRE
Prove (5.5).

<!-- p.103 -->
5.6 Homework Problems
77
5.6
More FRTs for Section 5.2.2
Extend the analysis in Section 5.2.2 using FRTs with other test statistics.
5.7
FRT for an SRE in Imbens and Rubin (2015)
Imbens and Rubin (2015) discussed an SRE from the Student/Teacher
Achievement Ratio experiment conducted in 1985–1986 in Tennessee. The
kindergarten data are below:
treatment = list(c(1,1,0,0),
c(1,1,0,0),
c(1,1,1,0,0),
c(1,1,0,0),
c(1,1,0,0),
c(1,1,0,0),
c(1,1,0,0),
c(1,1,1,1,0,0),
c(1,1,0,0),
c(1,1,0,0),
c(1,1,0,0),
c(1,1,1,0,0),
c(1,1,0,0),
c(1,1,0,0),
c(1,1,0,0),
c(1 ,1 ,0 ,0))
outcome = list(c(0.165 ,0.321 , -0.197 ,0.236) ,
c(0.918 , -0.202 ,1.19 ,0.117) ,
c(0.341 ,0.561 , -0.059 , -0.496 ,0.225) ,
c( -0.024 , -0.450 , -1.104 , -0.956) ,
c( -0.258 , -0.083 , -0.126 ,0.106) ,
c(1.151 ,0.707 ,0.597 , -0.495) ,
c(0.077 ,0.371 ,0.685 ,0.270) ,
c( -0.870 , -0.496 , -0.444 ,0.392 , -0.934 , -0.633) ,
c( -0.568 , -1.189 , -0.891 , -0.856) ,
c( -0.727 , -0.580 , -0.473 , -0.807) ,
c( -0.533 ,0.458 , -0.383 ,0.313) ,
c(1.001 ,0.102 ,0.484 ,0.474 ,0.140) ,
c(0.855 ,0.509 ,0.205 ,0.296) ,
c(0.618 ,0.978 ,0.742 ,0.175) ,
c( -0.545 ,0.234 , -0.434 , -0.293) ,
c( -0.240 , -0.150 ,0.355 , -0.130))
The strata correspond to schools, and the unit of analysis is the teacher or
class. The treatment equals 1 for small classes (13–17 students per teacher)
and 0 for regular classes (22–25 students per teacher). The outcome is the
standardized average mathematics score.
Reanalyze the Project STAR data below using the FRT. Use ˆτS, WS and
˜W in the FRT. Compare the p-values.

<!-- p.104 -->
78
5 Stratification and Post-Stratification
Remark: This book uses Z for the treatment indicator but Imbens and
Rubin (2015) use W.
5.8
A multi-center trial
Gould (1998, Table 1) reported the following data from a multi-center trial:
> multicenter = read.csv("multicenter.csv")
> multicenter
center n0 mean0
sd0 n1 mean1
sd1 n5 mean5
sd5
1
1
7
0.43 4.58
7
-5.43 5.53
8
-2.63 3.38
2
2 11
0.10 4.21 11
-2.59 3.95 12
-2.21 4.14
3
3
6
2.58 4.80
6
-3.94 4.25
7
1.29 7.39
4
4 10
-2.30 3.86 10
-1.23 5.17 10
-1.40 2.27
5
5 10
2.08 6.46 10
-6.70 7.45 10
-5.13 3.91
6
6
6
1.13 3.24
5
3.40 8.17
5
-1.59 3.19
7
7
5
1.20 7.85
6
-3.67 4.89
5
-1.40 2.61
8
8 12
-1.21 2.66 13
0.18 3.81 12
-4.08 6.32
9
9
8
1.13 5.28
8
-2.19 5.17
9
-1.96 5.84
10
10
9
-0.11 3.62 10
-2.00 5.35 10
0.60 3.53
11
11 15
-4.37 6.12 14
-2.68 5.34 15
-2.14 4.27
12
12
8
-1.06 5.27
9
0.44 4.39
9
-2.03 5.76
13
13 12
-0.08 3.32 12
-4.60 6.16 11
-6.22 5.33
14
14
9
0.00 5.20
9
-0.25 8.23
7
-3.29 5.12
15
15
6
1.83 5.85
7
-1.23 4.33
6
-1.00 2.61
16
16 14
-4.21 7.53 14
-2.10 5.78 12
-5.75 5.63
17
17 13
0.76 3.82 13
0.55 2.53 13
-0.63 5.41
18
18 15
-1.05 4.54 13
2.54 4.16 14
-2.80 2.89
19
19 15
2.07 4.88 15
-1.67 4.95 15
-3.43 4.71
20
20 11
-1.46 5.48 10
-1.99 5.63 10
-6.77 5.19
21
21
5
0.80 4.21
5
-3.35 4.73
5
-0.23 4.14
22
22 11
-2.92 5.42 10
-1.22 5.95 11
-4.45 6.65
23
23
9
-3.37 4.73
9
-1.38 4.17
7
0.57 2.70
24
24 12
-1.92 2.91 12
-0.66 3.55 12
-2.39 2.27
25
25
9
-3.89 4.76
9
-3.22 5.54
8
-1.23 4.91
26
26 15
-3.48 5.98 15
-2.13 3.25 14
-3.71 5.30
27
27 11
-1.91 6.49 12
-1.33 4.40 11
-1.52 4.68
28
28 10
-2.66 3.80 10
-1.29 3.18 10
-4.70 3.43
29
29 13
-0.77 4.73 13
-2.31 3.88 13
-0.47 4.95
This is a SRE with centers being the strata. The trial was conducted
to study the efficacy and tolerability of finasteride, a drug for treating benign
prostatic hyperplasia. Within each of the 29 centers, patients were randomized
into three arms: control, finasteride 1mg, and finasteride 5mg. The above
dataset provides summary statistics for the outcome, which is the change
from baseline in total symptom score. The total symptom score is the sum
of the responses to nine questions (score 0 to 4) about symptoms of various
aspects of impaired urinary ability. The meanings of the columns are:
1.
center: ID of the centers;

<!-- p.105 -->
5.6 Homework Problems
79
2.
n0, n1, n5: sample sizes under the three arms;
3.
mean0, mean1, mean5: means of the outcomes under the three
arms;
4.
sd0, sd1, sd5: standard deviations of the outcomes under the
three arms.
The individual-level outcomes are not reported so we cannot implement
the FRT. However, the Neymanian inference only requires the summary statis-
tics. Report the point estimators and variance estimators for comparing “fi-
nasteride 1mg” and “finasteride 5mg” to “control”, separately.
5.9
Data re-analyses
Re-analyze the LaLonde data used in Chapter 4.5.3. Conduct both Fisherian
and Neymanian inferences.
The original experiment is a CRE. Now we pretend that the original exper-
iment is an SRE. First, re-analyze the data pretending that the experiment
is stratified on the race (black, Hispanic, or other). Second, re-analyze the
data pretending that the experiment is stratified on marital status. Third, re-
analyze the data pretending that the experiment is stratified on the indicator
of a high school diploma.
Compare with the results obtained under a CRE.
5.10
Recommended reading
Miratrix et al. (2013) provided a solid theory for post-stratification and com-
pared it with stratification. A main theoretical result is that their difference
is small asymptotically although they can differ in finite samples.

<!-- p.106 -->

<!-- p.107 -->
6
Rerandomization and Regression
Adjustment
Stratification and post-stratification in Chapter 5 are duals for discrete co-
variates in the design and analysis of randomized experiments. How should
we deal with multidimensional, possibly continuous, covariates? We can dis-
cretize continuous covariates, but this is not an ideal strategy with many
covariates. Rerandomization and regression adjustment are duals for general
covariates, which are the topics for this chapter.
The following table summarizes the topics of Chapters 5 and 6:
design
analysis
discrete covariate
stratification
post-stratification
general covariate
rerandomization
regression adjustment
6.1
Rerandomization
6.1.1
Experimental design
Again we consider a finite population of n experimental units, where n1 of
them receive the treatment and n0 of them receive the control. Let Z =
(Z1, . . . , Zn) be the treatment vector for these units. Unit i has covariate
Xi ∈RK which can have continuous or binary components. Concatenate
them as an n × K covariate matrix X = (X1, . . . , Xn)T and center them at
mean zero ¯X = n−1 Pn
i=1 Xi = 0 to simplify the presentation.
The CRE balances the covariates in the treatment and control groups on
average, for instance, the difference in means of the covariates
ˆτX = n−1
1
n
X
i=1
ZiXi −n−1
0
n
X
i=1
(1 −Zi)Xi
has mean zero under the CRE. However, it can result in undesired covariate
balance across the treatment and control groups in the realized treatment
allocation, that is, the realized value of ˆτX is often not zero. Using the vector
form of Neyman (1923) in Problem 4.6 before, we can show that
cov(ˆτX) = 1
n1
S2
X + 1
n0
S2
X =
n
n1n0
S2
X,
81
