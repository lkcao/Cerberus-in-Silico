# II Randomized experiments > Stratification and Post-Stratification in Randomized Experiments > Practical questions

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 101-102. Cite as [Ding/038_practical_questions.md p.N].

<!-- p.101 -->
5.5 Practical questions
75
1
2
3
4
5
FALSE
9
5
4
5
6
TRUE
9
8
6
6
4
We can use the Neyman_SRE function defined before to compute the stratified
estimator and its estimated variance.
tauS = with(dat_physician ,
Neyman_SRE(z, gradesq34 , class_level ))
An important additional covariate is the baseline anemic indicator which
is quite important for predicting the outcome. Further conditioning the base-
line anemic indicator, we have an experiment with 5 × 2 = 10 strata, with
the treatment and control group sizes shown above. Again we can use the
Neyman_SRE function defined before to compute the post-stratified estimator
and its estimated variance.
> tauSPS = with(dat_physician , {
+
sps = interaction(class_level , anemic_base_re)
+
Neyman_SRE(z, gradesq34 , sps)
+ })
The following table compares these two estimators. The post-stratified
estimator yields a much smaller p-value.
est
se
t.stat
p.value
stratify
0.406
0.202
2.005
0.045
stratify and post-stratify
0.463
0.190
2.434
0.015
This example illustrates that post-stratification can be used not only in
the CRE but also in the SRE with additional discrete covariates.
5.5
Practical questions
How do we choose X to construct an SRE? Theoretically, X should be pre-
dictive of the potential outcomes. In some cases, the experimenter has enough
background knowledge about the predictive covariates based on, for exam-
ple, some pilot studies. Then the choice of X should be straightforward. In
some other cases, this background knowledge may not be clear enough. Ex-
perimenters instead choose X based on logistical convenience, for example, X
can be the indicator for the study areas or the cohort of students.
The choice of K is a related problem. Theoretically, more stratification
increases the estimation efficiency if all strata are large enough. However,
extremely large K may even decrease the estimation efficiency. In simulation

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
