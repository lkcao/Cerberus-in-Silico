# Estimation of Dynamic Causal Effects > HAC Standard Errors

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 367-369. Cite as [ITER/103_hac_standard_errors.md p.N].

<!-- p.367 -->
CHAPTER 15. ESTIMATION OF DYNAMIC CAUSAL EFFECTS
366
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
15.4
HAC Standard Errors
The error term ut in the distributed lag model (15.2) may be serially correlated due to serially correlated
determinants of Yt that are not included as regressors. When these factors are not correlated with the
regressors included in the model, serially correlated errors do not violate the assumption of exogeneity
such that the OLS estimator remains unbiased and consistent.
However, autocorrelated standard errors render the usual homoskedasticity-only and heteroskedasticity-
robust standard errors invalid and may cause misleading inference. HAC errors are a remedy.
Key Concept 15.2
HAC Standard errors
Problem:
If the error term ut in the distributed lag model (15.2) is serially correlated, statistical in-
ference that rests on usual (heteroskedasticity-robust) standard errors can be strongly misleading.
Solution:
Heteroskedasticity- and autocorrelation-consistent (HAC) estimators of the variance-covariance
matrix circumvent this issue. There are R functions like vcovHAC() from the package sandwich
which are convenient for computation of such estimators.
The package sandwich also contains the function NeweyWest(), an implementation of the HAC
variance-covariance estimator proposed by Newey and West (1987).
Consider the distributed lag regression model with no lags and a single regressor Xt
Yt = β0 + β1Xt + ut,
with autocorrelated errors. A brief derivation of
∼σ
2
b
β1 = bσ2
b
β1
bft,
(15.4)
the so-called Newey-West variance estimator for the variance of the OLS estimator of β1 is presented
in Chapter 15.4 of the book. bσ2
b
β1 in (15.4) is the heteroskedasticity-robust variance estimate of bβ1 and
bft = 1 + 2
m−1
X
j=1
m −j
m

∼ρj
(15.5)
is a correction factor that adjusts for serially correlated errors and involves estimates of m −1
autocorrelation coefficients
∼ρj. As it turns out, using the sample autocorrelation as implemented in
acf() to estimate the autocorrelation coefficients renders (15.4) inconsistent, see pp. 650-651 of the
book for a detailed argument. Therefore, we use a somewhat different estimator. For a time series X
we have
∼ρj =
PT
t=j+1 ˆvtˆvt−j
PT
t=1 ˆv2
t
, with ˆv = (Xt −X)ˆut.

<!-- p.368 -->
CHAPTER 15. ESTIMATION OF DYNAMIC CAUSAL EFFECTS
367
We implement this estimator in the function acf_c() below.
m in (15.5) is a truncation parameter to be chosen. A rule of thumb for choosing m is
m =
l
0.75 · T 1/3m
.
(15.6)
We simulate a time series that, as stated above, follows a distributed lag model with autocorrelated
errors and then show how to compute the Newey-West HAC estimate of SE(bβ1) using R. This is done
via two separate but, as we will see, identical approaches: at first we follow the derivation presented in
the book step-by-step and compute the estimate “manually”. We then show that the result is exactly
the estimate obtained when using the function NeweyWest().
# function that computes rho tilde
acf_c <- function(x, j) {
return(
t(x[-c(1:j)]) %*% na.omit(Lag(x, j)) / t(x) %*% x
)
}
# simulate time series with serially correlated errors
set.seed(1)
N <- 100
eps <- arima.sim(n = N, model = list(ma = 0.5))
X <- runif(N, 1, 10)
Y <- 0.5 * X + eps
# compute OLS residuals
res <- lm(Y ~ X)$res
# compute v
v <- (X - mean(X)) * res
# compute robust estimate of beta_1 variance
var_beta_hat <- 1/N * (1/(N-2) * sum((X - mean(X))ˆ2 * resˆ2) ) /
(1/N * sum((X - mean(X))ˆ2))ˆ2
# rule of thumb truncation parameter
m <- floor(0.75 * Nˆ(1/3))
# compute correction factor
f_hat_T <- 1 + 2 * sum(
(m - 1:(m-1))/m * sapply(1:(m - 1), function(i) acf_c(x = v, j = i))
)
# compute Newey-West HAC estimate of the standard error
sqrt(var_beta_hat * f_hat_T)
#> [1] 0.04036208
For the code to be reusable in other applications, we use sapply() to estimate the m−1 autocorrelations
∼ρj.

<!-- p.369 -->
CHAPTER 15. ESTIMATION OF DYNAMIC CAUSAL EFFECTS
368
# Using NeweyWest():
NW_VCOV <- NeweyWest(lm(Y ~ X),
lag = m - 1, prewhite = F,
adjust = T)
# compute standard error
sqrt(diag(NW_VCOV))[2]
#>
X
#> 0.04036208
By choosing lag = m-1 we ensure that the maximum order of autocorrelations used is m −1 — just
as in equation (15.5). Notice that we set the arguments prewhite = F and adjust = T to ensure that
the formula (15.4) is used and finite sample adjustments are made.
We find that the computed standard errors coincide. Of course, a variance-covariance matrix estimate
as computed by NeweyWest() can be supplied as the argument vcov in coeftest() such that HAC
t-statistics and p-values are provided by the latter.
example_mod <- lm(Y ~ X)
coeftest(example_mod, vcov = NW_VCOV)
#>
#> t test of coefficients:
#>
#>
Estimate Std. Error t value Pr(>|t|)
#> (Intercept) 0.542310
0.235423
2.3036
0.02336 *
#> X
0.423305
0.040362 10.4877
< 2e-16 ***
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
15.5
Estimation of Dynamic Causal Effects with Strictly Exo-
geneous Regressors
In general, the errors in a distributed lag model are correlated which necessitates usage of HAC standard
errors for valid inference. If, however, the assumption of exogeneity (the first assumption stated in Key
Concept 15.1) is replaced by strict exogeneity, that is,
E(ut| . . . , Xt+1, Xt, Xt−1, . . . ) = 0,
more efficient approaches than OLS estimation of the coefficients become available. For a general
distributed lag model with r lags and AR(p) errors, these approaches are summarized in Key Concept
15.4.
