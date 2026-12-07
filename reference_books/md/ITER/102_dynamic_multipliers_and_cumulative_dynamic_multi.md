# Estimation of Dynamic Causal Effects > Dynamic Multipliers and Cumulative Dynamic Multipliers

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 365-367. Cite as [ITER/102_dynamic_multipliers_and_cumulative_dynamic_multi.md p.N].

<!-- p.365 -->
CHAPTER 15. ESTIMATION OF DYNAMIC CAUSAL EFFECTS
364
Key Concept 15.1
The Distributed Lag Model and Exogeneity
The general distributed lag model is
Yt = β0 + β1Xt + β2Xt−1 + β3Xt−2 + · · · + βr+1Xt−r + ut,
(15.2)
where it is assumed that
1. X is an exogenous variable,
E(ut|Xt, Xt−1, Xt−2, . . . ) = 0.
2.
(a) Xt, Yt have a stationary distribution.
(b) (Yt, Xt) and (Yt−j, Xt−j) become independently distributed as j gets large.
3. Large outliers are unlikely. In particular, we need that all the variables have more than
eight finite moments — a stronger assumption than before (four finite moments) that is
required for computation of the HAC covariance matrix estimator.
4. There is no perfect multicollinearity.
The distributed lag model may be extended to include contemporaneous and past values of
additional regressors.
On the assumption of exogeneity
• There is another form of exogeneity termed strict exogeneity which assumes
E(ut| . . . , Xt+2, Xt+1, Xt, Xt−1, Xt−2, . . . ) = 0,
that is the error term has mean zero conditional on past, present and future values of X.
Strict exogeneity implies exogeneity (as defined in 1. above) but not the other way around.
From this point on we will therefore distinguish between exogeneity and strict exogeneity.
• Exogeneity as in 1. suffices for the OLS estimators of the coefficient in distributed lag
models to be consistent. However, if the the assumption of strict exogeneity is valid, more
efficient estimators can be applied.
15.3
Dynamic Multipliers and Cumulative Dynamic Multipli-
ers
The following terminology regarding the coefficients in the distributed lag model (15.2) is useful for
upcoming applications:
• The dynamic causal effect is also called the dynamic multiplier. βh+1 in (15.2) is the h-period
dynamic multiplier.
• The contemporaneous effect of X on Y , β1, is termed the impact effect.
• The h-period cumulative dynamic multiplier of a unit change in X and Y is defined as the

<!-- p.366 -->
CHAPTER 15. ESTIMATION OF DYNAMIC CAUSAL EFFECTS
365
cumulative sum of the dynamic multipliers. In particular, β1 is the zero-period cumulative
dynamic multiplier, β1 + β2 is the one-period cumulative dynamic multiplier and so forth.
The cumulative dynamic multipliers of the distributed lag model (15.2) are the coefficients
δ1, δ2, . . . , δr, δr+1 in the modified regression
Yt = δ0 + δ1∆Xt + δ2∆Xt−1 + · · · + δr∆Xt−r+1 + δr+1Xt−r + ut,
(15.3)
and thus can be directly estimated using OLS which makes it convenient to compute their HAC
standard errors. δr+1 is called the long-run cumulative dynamic multiplier.
It is straightforward to compute the cumulative dynamic multipliers for (15.1), the estimated dis-
tributed lag regression of changes in orange juice concentrate prices on freezing degree days, using the
corresponding model object orange_DLM and the function cumsum().
# compute cumulative multipliers
cum_mult <-cumsum(orange_DLM$coefficients[-1])
# rename entries
names(cum_mult) <- paste(0:6, sep = "-", "period CDM")
cum_mult
#> 0-period CDM 1-period CDM 2-period CDM 3-period CDM 4-period CDM 5-period CDM
#>
0.4714329
0.6164542
0.6748177
0.7489835
0.7852874
0.8340436
#> 6-period CDM
#>
0.8842895
Translating the distributed lag model with six lags of FDD to (15.3), we see that the OLS coefficient
estimates in this model coincide with the multipliers stored in cum_mult.
# estimate cumulative dynamic multipliers using the modified regression
cum_mult_reg <-dynlm(FOJC_pctc ~ d(FDD) + d(L(FDD,1:5)) + L(FDD,6))
coef(cum_mult_reg)[-1]
#>
d(FDD) d(L(FDD, 1:5))1 d(L(FDD, 1:5))2 d(L(FDD, 1:5))3 d(L(FDD, 1:5))4
#>
0.4714329
0.6164542
0.6748177
0.7489835
0.7852874
#> d(L(FDD, 1:5))5
L(FDD, 6)
#>
0.8340436
0.8842895
As noted above, using a model specification as in (15.3) allows to easily obtain standard errors for the
estimated dynamic cumulative multipliers.
# obtain coefficient summary that reports HAC standard errors
coeftest(cum_mult_reg, vcov. = vcovHAC)
#>
#> t test of coefficients:
#>
#>
Estimate Std. Error t value
Pr(>|t|)
#> (Intercept)
-0.69296
0.23668 -2.9278 0.0035431 **
#> d(FDD)
0.47143
0.13583
3.4709 0.0005562 ***
#> d(L(FDD, 1:5))1
0.61645
0.13145
4.6896 3.395e-06 ***
#> d(L(FDD, 1:5))2
0.67482
0.16009
4.2151 2.882e-05 ***
#> d(L(FDD, 1:5))3
0.74898
0.17263
4.3387 1.682e-05 ***
#> d(L(FDD, 1:5))4
0.78529
0.17351
4.5260 7.255e-06 ***
#> d(L(FDD, 1:5))5
0.83404
0.18236
4.5737 5.827e-06 ***
#> L(FDD, 6)
0.88429
0.19303
4.5810 5.634e-06 ***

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
