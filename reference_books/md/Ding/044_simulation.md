# II Randomized experiments > Rerandomization and Regression Adjustment > Simulation

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 119-121. Cite as [Ding/044_simulation.md p.N].

<!-- p.119 -->
6.4 Simulation
93
TABLE 6.2: Design and analysis of experiments
analysis
CRE
ˆτ (Neyman, 1923)
1
−→
ˆτL (Lin, 2013)
design
2
y
y4
ReM
ˆτ (Li et al., 2018b)
3
−→
ˆτL (Li and Ding, 2020)
6.4
Simulation
Angrist et al. (2009) conducted an experiment to evaluate different strate-
gies to improve academic performance among college freshmen in a Canadian
university. Here I use a subset of the original data, focusing on the control
group and the treatment group offered academic support services and finan-
cial incentives for good grades. The outcome is the GPA at the end of the
first year. I impute the missing outcomes with the observed average which is
somewhat arbitrary (see Problem 6.14). Two covariates are the gender and
baseline GPA.
angrist
= read.dta("star.dta")
angrist2
= subset(angrist , control == 1|| sfsp == 1)
## imputing
missing
outcomes
y = angrist2$GPA_year1
meany
= mean(y, na.rm = TRUE)
y = ifelse(is.na(y), meany , y)
z = angrist2$sfsp
x = angrist2[, c("female", "gpa0")]
The following code gives the results based on the unadjusted and adjusted
estimators.
> ## unadjusted
estimator
> fit_unadj = lm(y ~ z)
> ace_unadj = coef(fit_unadj )[2]
> se_unadj
= sqrt(hccm(fit_unadj , type = "hc2")[2, 2])
>
> ## regression
adjustment
> x
= scale(x)
> fit_adj
= lm(y ~ z*x)
> ace_adj
= coef(fit_adj )[2]
> se_adj
= sqrt(hccm(fit_adj , type = "hc2")[2, 2])
>
> res = c(ace_unadj , ace_adj , se_unadj , se_adj)
> dim(res) = c(2, 2)
> t.stat
= res[, 1]/res[, 2]
> p.value
= 2*pnorm(abs(t.stat), lower.tail = FALSE)
> res
= cbind(res , t.stat , p.value)

<!-- p.120 -->
94
6 Rerandomization and Regression Adjustment
rescale = 0.1
rescale = 0.25
cre.N
cre.L
rem.N
rem.L
cre.N
cre.L
rem.N
rem.L
−0.10
−0.05
0.00
0.05
0.10
method
estimate
FIGURE 6.2: Simulation with 2000 Monte Carlo replicates and a = 0.05 for
ReM
> rownames(res) = c("Neyman", "Lin")
> colnames(res) = c("estimate", "s.e.", "t-stat", "p-value")
> round(res , 3)
estimate
s.e. t-stat p-value
Neyman
0.054
0.076
0.719
0.472
Lin
0.075
0.072
1.036
0.300
The adjusted estimator has a smaller standard error although it gives the
same insignificant result as the unadjusted estimator.
I also use this dataset to conduct simulation studies to evaluate the four
design and analysis strategies summarized in Table 6.2. I fit quadratic func-
tions of the outcome on the covariates and use them to impute all the missing
potential outcomes, separately for the treated and control groups. To show the
improvement of ReM and regression adjustment, I also rescale the error terms
by 0.1 and 0.25 to increase the signal-to-noise ratio. With the imputed Science
Table, I generate 2000 treatments, obtain the observed data, and calculate the
estimators. In the simulation, the “true” outcome model is nonlinear, but we
still use linear adjustment for estimation. By doing this, we can evaluate the
properties of the estimators even when the linear model is misspecified.
Figure 6.2 shows the violin plots4 of the four combinations, subtracting
the true τ from the estimates. As predicted by the theory, all estimators are
nearly unbiased, and both ReM and regression adjustment improve efficiency.
They are more effective when the noise level is smaller.
4A violin plot is similar to a box plot, with the addition of a rotated kernel density plot
on each side.

<!-- p.121 -->
6.6 Final remarks
95
6.5
Final remarks
ReM uses the Mahalanobis distance as the balance criterion. We can consider
general rerandomization with the balance criterion defined as a function of
Z and X. For example, we can use the following criterion based on marginal
tests for all coordinates of Xi = (xi1, . . . , xiK)T. We accept Z if and only if

ˆτxk
q
n
n1n0 S2
xk

≤a
(k = 1, . . . , K)
(6.13)
for some predetermined constant a > 0, where S2
xk is the finite-population
variance of covariate xik. For example, a is some upper quantile of a stan-
dard Normal distribution. See Zhao and Ding (2021b) for the theory for the
rerandomization based on criterion (6.13) as well as other criteria.
With a continuous outcome, Fisher’s ANCOVA has been the standard
approach for many years. Lin (2013)’s improvement has better theoretical
properties even when the linear model is misspecified. With a binary outcome,
it is common to use the coefficient of the treatment in the logistic regression of
the observed outcome on the intercept, the treatment indicator, and covariates
to estimate the causal effects. However, Freedman (2008c) showed that this
logistic regression does not have nice properties under the potential outcomes
framework. Even if the logistic model is correct, the coefficient estimates the
conditional odds ratio (see Chapter B.6) which may not be the parameter of
interest; when the logistic model is incorrect, it is even harder to interpret
the coefficient. From the discussion above, if the parameter of interest is the
average causal effect, we can still use Lin (2013)’s estimator to analyze the
binary outcome data in the CRE. Guo and Basse (2023) extend Lin (2013)’s
theory to allow for using generalized linear models to construct estimators for
the average causal effect under the potential outcomes framework.
Other extensions of Lin (2013)’s theory focus on high dimensional covari-
ates. Bloniarz et al. (2016) focus on the regime with many covariates than the
sample size, and suggest replacing the OLS fits with the least absolute shrink-
age and selection operator (LASSO) fits (Tibshirani, 1996) of the outcome on
the intercept, the treatment, covariates and their interactions. Lei and Ding
(2021) focus on the regime with a diverging number of covariates without as-
suming sparsity, and under certain regularity conditions, they show that Lin
(2013)’s estimator is still consistent and asymptotically Normal. Wager et al.
(2016) propose to use machine learning methods to analyze high dimensional
experimental data.
