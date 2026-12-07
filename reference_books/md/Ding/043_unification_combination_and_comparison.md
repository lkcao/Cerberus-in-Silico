# II Randomized experiments > Rerandomization and Regression Adjustment > Unification, combination, and comparison

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 118-119. Cite as [Ding/043_unification_combination_and_comparison.md p.N].

<!-- p.118 -->
92
6 Rerandomization and Regression Adjustment
predictor of the outcome, the gain score gi = Yi −Xi often has a much smaller
variance than the outcome itself. In this case, ˆτ(1, 1) often greatly reduces the
variance of the simple difference in means of the outcome. See Problem 6.12
for more details.
In theory, Lin (2013)’s estimator is always more efficient than ˆτ(1, 1) with
large samples. However, Lin (2013)’s estimator is biased in finite samples,
whereas ˆτ(1, 1) is always unbiased.
6.2.4
Extension to the SRE
It is possible that we have an experiment stratified on a discrete variable C
and we also observe additional covariates X. If all strata are large, then we
can obtain Lin (2013)’s estimators within strata ˆτL,[k] and obtain the final
estimator as
ˆτL,S =
K
X
k=1
π[k]ˆτL,[k].
A conservative variance estimator is
ˆVL,S =
K
X
k=1
π2
[k] ˆVehw,[k],
where ˆVehw,[k] is the EHW variance estimator from the OLS fit of the outcome
on the intercept, the treatment indicator, the covariates, and their interactions
within stratum k. Importantly, we need to center covariates by their stratum-
specific means.
6.3
Unification, combination, and comparison
Li and Ding (2020) unified the literature and showed that we can combine
rerandomization and regression adjustment. That is, if we rerandomize in
the design stage, we can use Lin (2013)’s estimator with the EHW standard
error in the analysis stage. The combination of rerandomization and regression
adjustment improves covariate balance in the design stage and estimation
efficiency in the analysis stage.
Table 6.2 summarizes the literature from Neyman (1923) to Li and Ding
(2020). Arrow 1 illustrates the efficiency gain of covariate adjustment in the
CRE: asymptotically, ˆτL has a smaller variance than ˆτ. Arrow 2 illustrates the
efficiency gain of ReM: asymptotically, ˆτ has narrower quantile ranges under
the ReM than under the CRE. Arrows 3 and 4 illustrate the benefits of the
combination of ReM and the CRE.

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
