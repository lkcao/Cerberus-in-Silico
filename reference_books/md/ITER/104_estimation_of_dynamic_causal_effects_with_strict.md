# Estimation of Dynamic Causal Effects > Estimation of Dynamic Causal Effects with Strictly Exogeneous Regressors

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 369-375. Cite as [ITER/104_estimation_of_dynamic_causal_effects_with_strict.md p.N].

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

<!-- p.370 -->
CHAPTER 15. ESTIMATION OF DYNAMIC CAUSAL EFFECTS
369
Key Concept 15.4
Estimation of Dynamic Multipliers Under Strict Exogeneity
Consider the general distributed lag model with r lags and errors following an AR(p) process,
Yt = β0 + β1Xt + β2Xt−1 + · · · + βr+1Xt−r + ut
(15.7)
ut = ϕ1ut−1 + ϕut−2 + · · · + ϕput−p +
∼ut.
(15.8)
Under strict exogeneity of Xt, one may rewrite the above model in the ADL specification
Yt = α0 + ϕ1Yt−1 + ϕ2Yt−2 + · · · + ϕpYt−p
+ δ0Xt + δ1Xt−1 + · · · + δqXt−q +
∼ut
where q = r + p and compute estimates of the dynamic multipliers β1, β2, . . . , βr+1 using OLS
estimates of ϕ1, ϕ2, . . . , ϕp, δ0, δ1, . . . , δq.
An alternative is to estimate the dynamic multipliers using feasible GLS, that is to apply the
OLS estimator to a quasi-difference specification of (??). Under strict exogeneity, the feasible
GLS approach is the BLUE estimator for the dynamic multipliers in large samples.
On the one hand, as demonstrated in Chapter 15.5 of the book, OLS estimation of the ADL
representation can be beneficial for estimation of the dynamic multipliers in large distributed lag
models because it allows for a more parsimonious model that may be a good approximation to
the large model. On the other hand, the GLS approach is more efficient than the ADL estimator
if the sample size is large.
We shortly review how the different representations of a small distributed lag model can be obtained
and show how this specification can be estimated by OLS and GLS using R.
The model is
Yt = β0 + β1Xt + β2Xt−1 + ut,
(15.9)
so a change in X is modeled to effect Y contemporaneously (β1) and in the next period (β2). The error
term ut is assumed to follow an AR(1) process,
ut = ϕ1ut−1 +
∼ut,
where
∼ut is serially uncorrelated.
One can show that the ADL representation of this model is
Yt = α0 + ϕ1Yt−1 + δ0Xt + δ1Xt−1 + δ2Xt−2 +
∼ut,
(15.10)
with the restrictions
β1 = δ0,
β2 = δ1 + ϕ1δ0,
see p. 657 of the book.
Quasi-Differences
Another way of writing the ADL(1,2) representation (15.10) is the quasi-difference model
∼
Y t = α0 + β1
∼
Xt + β2
∼
Xt−1 +
∼ut,
(15.11)

<!-- p.371 -->
CHAPTER 15. ESTIMATION OF DYNAMIC CAUSAL EFFECTS
370
where
∼
Y t = Yt −ϕ1Yt−1 and
∼
Xt = Xt −ϕ1Xt−1. Notice that the error term
∼ut is uncorrelated in both
models and, as shown in Chapter 15.5 of the book,
E(ut|Xt+1, Xt, Xt−1, . . . ) = 0,
which is implied by the assumption of strict exogeneity.
We continue by simulating a time series of 500 observations using the model (15.9) with β1 = 0.1,
β2 = 0.25, ϕ = 0.5 and
∼ut ∼N(0, 1) and estimate the different representations, starting with the
distributed lag model (15.9).
# set seed for reproducibility
set.seed(1)
# simulate a time series with serially correlated errors
obs <- 501
eps <- arima.sim(n = obs-1 , model = list(ar = 0.5))
X <- arima.sim(n = obs, model = list(ar = 0.25))
Y <- 0.1 * X[-1] + 0.25 * X[-obs] + eps
X <- ts(X[-1])
# estimate the distributed lag model
dlm <- dynlm(Y ~ X + L(X))
Let us check that the residuals of this model exhibit autocorrelation using acf().
# check that the residuals are serially correlated
acf(residuals(dlm))
0
5
10
15
20
25
0.0
0.4
0.8
Lag
ACF
Series  residuals(dlm)
In particular, the pattern reveals that the residuals follow an autoregressive process, as the sample
autocorrelation function decays quickly for the first few lags and is probably zero for higher lag orders.
In any case, HAC standard errors should be used.
# coefficient summary using the Newey-West SE estimates
coeftest(dlm, vcov = NeweyWest, prewhite = F, adjust = T)
#>

<!-- p.372 -->
CHAPTER 15. ESTIMATION OF DYNAMIC CAUSAL EFFECTS
371
#> t test of coefficients:
#>
#>
Estimate Std. Error t value
Pr(>|t|)
#> (Intercept) 0.038340
0.073411
0.5223
0.601717
#> X
0.123661
0.046710
2.6474
0.008368 **
#> L(X)
0.247406
0.046377
5.3347 1.458e-07 ***
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
OLS Estimation of the ADL Model
Next, we estimate the ADL(1,2) model (15.10) using OLS. The errors are uncorrelated in this represen-
tation of the model. This statement is supported by a plot of the sample autocorrelation function of
the residual series.
# estimate the ADL(2,1) representation of the distributed lag model
adl21_dynamic <- dynlm(Y ~ L(Y) + X + L(X, 1:2))
# plot the sample autocorrelaltions of residuals
acf(adl21_dynamic$residuals)
0
5
10
15
20
25
0.0
0.4
0.8
Lag
ACF
Series  adl21_dynamic$residuals
The estimated coefficients of adl21_dynamic$coefficients are not the dynamic multipliers we are
interested in, but instead can be computed according to the restrictions in (15.10), where the true
coefficients are replaced by the OLS estimates.
# compute estimated dynamic effects using coefficient restrictions
# in the ADL(2,1) representation
t <- adl21_dynamic$coefficients
c("hat_beta_1" = t[3],
"hat_beta_2" = t[4] + t[3] * t[2])
#>
hat_beta_1.X hat_beta_2.L(X, 1:2)1
#>
0.1176425
0.2478484

<!-- p.373 -->
CHAPTER 15. ESTIMATION OF DYNAMIC CAUSAL EFFECTS
372
GLS Estimation
Strict exogeneity allows for OLS estimation of the quasi-difference model (15.11). The idea of applying
the OLS estimator to a model where the variables are linearly transformed, such that the model errors
are uncorrelated and homoskedastic, is called generalized least squares (GLS).
The OLS estimator in (15.11) is called the infeasible GLS estimator because
∼
Y and
∼
X cannot be
computed without knowing ϕ1, the autoregressive coefficient in the error AR(1) model, which is generally
unknown in practice.
Assume we knew that ϕ = 0.5. We then may obtain the infeasible GLS estimates of the dynamic
multipliers in (15.9) by applying OLS to the transformed data.
# GLS: estimate quasi-differenced specification by OLS
iGLS_dynamic <- dynlm(I(Y- 0.5 * L(Y)) ~ I(X - 0.5 * L(X)) + I(L(X) - 0.5 * L(X, 2)))
summary(iGLS_dynamic)
#>
#> Time series regression with "ts" data:
#> Start = 3, End = 500
#>
#> Call:
#> dynlm(formula = I(Y - 0.5 * L(Y)) ~ I(X - 0.5 * L(X)) + I(L(X) -
#>
0.5 * L(X, 2)))
#>
#> Residuals:
#>
Min
1Q
Median
3Q
Max
#> -3.0325 -0.6375 -0.0499
0.6658
3.7724
#>
#> Coefficients:
#>
Estimate Std. Error t value Pr(>|t|)
#> (Intercept)
0.01620
0.04564
0.355
0.72273
#> I(X - 0.5 * L(X))
0.12000
0.04237
2.832
0.00481 **
#> I(L(X) - 0.5 * L(X, 2))
0.25266
0.04237
5.963 4.72e-09 ***
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
#>
#> Residual standard error: 1.017 on 495 degrees of freedom
#> Multiple R-squared:
0.07035,
Adjusted R-squared:
0.0666
#> F-statistic: 18.73 on 2 and 495 DF,
p-value: 1.442e-08
The feasible GLS estimator uses preliminary estimation of the coefficients in the presumed error term
model, computes the quasi-differenced data and then estimates the model using OLS. This idea was
introduced by Cochrane and Orcutt (1949) and can be extended by continuing this process iteratively.
Such a procedure is implemented in the function cochrane.orcutt() from the package orcutt.
X_t <- c(X[-1])
# create first lag
X_l1 <- c(X[-500])
Y_t <- c(Y[-1])
# iterated cochrane-orcutt procedure
summary(cochrane.orcutt(lm(Y_t ~ X_t + X_l1)))
#> Call:

<!-- p.374 -->
CHAPTER 15. ESTIMATION OF DYNAMIC CAUSAL EFFECTS
373
#> lm(formula = Y_t ~ X_t + X_l1)
#>
#>
Estimate Std. Error t value
Pr(>|t|)
#> (Intercept) 0.032885
0.085163
0.386
0.69956
#> X_t
0.120128
0.042534
2.824
0.00493 **
#> X_l1
0.252406
0.042538
5.934 5.572e-09 ***
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
#>
#> Residual standard error: 1.0165 on 495 degrees of freedom
#> Multiple R-squared:
0.0704 ,
Adjusted R-squared:
0.0666
#> F-statistic: 18.7 on 2 and 495 DF,
p-value: < 1.429e-08
#>
#> Durbin-Watson statistic
#> (original):
1.06907 , p-value: 1.05e-25
#> (transformed): 1.98192 , p-value: 4.246e-01
Some more sophisticated methods for GLS estimation are provided with the package nlme. The function
gls() can be used to fit linear models by maximum likelihood estimation algorithms and allows to
specify a correlation structure for the error term.
# feasible GLS maximum likelihood estimation procedure
summary(gls(Y_t ~ X_t + X_l1, correlation = corAR1()))
#> Generalized least squares fit by REML
#>
Model: Y_t ~ X_t + X_l1
#>
Data: NULL
#>
AIC
BIC
logLik
#>
1451.847 1472.88 -720.9235
#>
#> Correlation Structure: AR(1)
#>
Formula: ~1
#>
Parameter estimate(s):
#>
Phi
#> 0.4668343
#>
#> Coefficients:
#>
Value
Std.Error
t-value p-value
#> (Intercept) 0.03929124 0.08530544 0.460595
0.6453
#> X_t
0.11986994 0.04252270 2.818963
0.0050
#> X_l1
0.25287471 0.04252497 5.946500
0.0000
#>
#>
Correlation:
#>
(Intr) X_t
#> X_t
0.039
#> X_l1 0.037
0.230
#>
#> Standardized residuals:
#>
Min
Q1
Med
Q3
Max
#> -3.00075518 -0.64255522 -0.05400347
0.69101814
3.28555793
#>
#> Residual standard error: 1.14952
#> Degrees of freedom: 499 total; 496 residual

<!-- p.375 -->
CHAPTER 15. ESTIMATION OF DYNAMIC CAUSAL EFFECTS
374
Notice that in this example, the coefficient estimates produced by GLS are somewhat closer to their
true values and that the standard errors are the smallest for the GLS estimator.
15.6
Orange Juice Prices and Cold Weather
This section investigates the following two questions using the time series regression methods discussed
here:
• How persistent is the effect of a single freeze on orange juice concentrate prices?
• Has the effect been stable over the whole time span?
We start by estimating dynamic causal effects with a distributed lag model where %ChgOJCt is
regressed on FDDt and 18 lags. A second model specification considers a transformation of the the
distributed lag model which allows to estimate the 19 cumulative dynamic multipliers using OLS. The
third model, adds 11 binary variables (one for each of the months from February to December) to
adjust for a possible omitted variable bias arising from correlation of FDDt and seasons by adding
season(FDD) to the right hand side of the formula of the second model.
# estimate distributed lag models of frozen orange juice price changes
FOJC_mod_DM <- dynlm(FOJC_pctc ~ L(FDD, 0:18))
FOJC_mod_CM1 <- dynlm(FOJC_pctc ~ L(d(FDD), 0:17) + L(FDD, 18))
FOJC_mod_CM2 <- dynlm(FOJC_pctc ~ L(d(FDD), 0:17) + L(FDD, 18) + season(FDD))
The above models include a large number of lags with default labels that correspond to the degree of
differencing and the lag orders which makes it somewhat cumbersome to read the output. The regressor
labels of a model object may be altered by overriding the attribute names of the coefficient section
using the function attr(). Thus, for better readability we use the lag orders as regressor labels.
# set lag orders as regressor labels
attr(FOJC_mod_DM$coefficients, "names")[1:20] <- c("(Intercept)", as.character(0:18))
attr(FOJC_mod_CM1$coefficients, "names")[1:20] <- c("(Intercept)", as.character(0:18))
attr(FOJC_mod_CM2$coefficients, "names")[1:20] <- c("(Intercept)", as.character(0:18))
Next, we compute HAC standard errors for each model using NeweyWest() and gather the results in a
list which is then supplied as the argument se to the function stargazer(), see below. The sample
consists of 612 observations:
length(FDD)
#> [1] 612
According to (15.6), the rule of thumb for choosing the HAC standard error truncation parameter m,
we choose
m =
l
0.75 · 6121/3m
= ⌈6.37⌉= 7.
To check for sensitivity of the standard errors to different choices of the truncation parameter in the
model that is used to estimate the cumulative multipliers, we also compute the Newey-West estimator
for m = 14.
# gather HAC standard error errors in a list
SEs <- list(sqrt(diag(NeweyWest(FOJC_mod_DM, lag = 7, prewhite = F))),
sqrt(diag(NeweyWest(FOJC_mod_CM1, lag = 7, prewhite = F))),
sqrt(diag(NeweyWest(FOJC_mod_CM1, lag = 14, prewhite = F))),
sqrt(diag(NeweyWest(FOJC_mod_CM2, lag = 7, prewhite = F))))
The results are then used to reproduce the outcomes presented in Table 15.1 of the book.
