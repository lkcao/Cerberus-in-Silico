# II Randomized experiments > Rerandomization and Regression Adjustment

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 107-107. Cite as [Ding/040_rerandomization_and_regression_adjustment.md p.N].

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
