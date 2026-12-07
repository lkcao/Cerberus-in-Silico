# II Randomized experiments > Bridging Finite and Super Population Causal Inference > Simulation under the CRE: the super population perspective

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 158-159. Cite as [Ding/065_simulation_under_the_cre_the_super_population_pe.md p.N].

<!-- p.158 -->
132
9 Bridging finite and super population causal inference
9.2
Simulation under the CRE: the super population
perspective
The following linestimator function can compute Lin (2013)’s estimator, the
EHW standard error, and the corrected standard error based on (9.4) for the
super population.
library("car")
linestimator = function(Z, Y, X){
## standardize X
X
= scale(X)
n
= dim(X)[1]
p
= dim(X)[2]
## fully
interacted
OLS
linreg = lm(Y ~ Z*X)
est
= coef(linreg )[2]
vehw
= hccm(linreg )[2, 2]
## super
population
correction
inter
= coef(linreg )[(p+3):(2*p+2)]
vsuper = vehw + sum(inter*(cov(X)%*%inter ))/n
c(est , sqrt(vehw), sqrt(vsuper ))
}
I then use simulation to compare the EHW standard error and the cor-
rected standard error. I choose sample size n = 500 and use 2000 Monte Carlo
repetitions. The potential outcomes are nonlinear in covariates and the error
terms are not Normal. The true average causal effect equals 0.
res = replicate (2000 , {
n
= 500
X
= matrix(rnorm(n*2), n, 2)
Y1 = X[, 1] + X[, 1]^2 + runif(n,
-0.5, 0.5)
Y0 = X[, 2] + X[, 2]^2 + runif(n, -1, 1)
Z
= rbinom(n, 1, 0.6)
Y
= Z*Y1 + (1-Z)*Y0
linestimator(Z, Y, X)
})
The following results confirm the theory. First, Lin (2013)’s estimator is
nearly unbiased. Second, the average EHW standard error is smaller than the
empirical standard derivation, resulting in undercoverage of the 95% confi-
dence intervals. Third, the average corrected standard error for super popula-
tion is nearly identical to the empirical standard derivation, resulting in more
accurate coverage of the 95% confidence intervals.

<!-- p.159 -->
9.3 Extension to the SRE
133
> ## bias
> mean(res[1, ])
[1]
-0.0001247585
> ## empirical
standard
deviation
> sd(res[1, ])
[1]
0.1507773
> ## estimated
EHW
standard
error
> mean(res[2, ])
[1]
0.1388657
> ## coverage
based on EHW
standard
error
> mean ((res[1, ] -1.96*res[2, ])*(res[1, ]+1.96*res[2, ]) <=0)
[1] 0.927
> ## estimated
super
population
standard
error
> mean(res[3, ])
[1]
0.1531519
> ## coverage
based on population
standard
error
> mean ((res[1, ] -1.96*res[3, ])*(res[1, ]+1.96*res[3, ]) <=0)
[1] 0.9525
9.3
Extension to the SRE
We can extend the discussion in Section 9.1 to the SRE since it is equivalent to
independent CREs within strata. The notation below will be slightly different
from that in Chapter 5.
Assume that
{Zi, Yi(1), Yi(0), Xi}
IID
∼{Z, Y (1), Y (0), X}.
With a discrete covariate Xi ∈{1, . . . , K}, we can formulate the SRE as
below.
Definition 9.4 (SRE under the super population framework) We have
Z
{Y (1), Y (0)} | X.
Under Definition 9.4, the conditional average causal effect can be rewritten
as
τ[k]
=
E{Y (1) −Y (0) | X = k}
=
E(Y | Z = 1, X = k) −E(Y | Z = 0, X = k),
