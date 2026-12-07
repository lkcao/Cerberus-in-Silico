# Additional Topics in Time Series Regression

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 383-384. Cite as [ITER/106_additional_topics_in_time_series_regression.md p.N].

<!-- p.383 -->
Chapter 16
Additional Topics in Time Series
Regression
This chapter discusses the following advanced topics in time series regression and demonstrates how
core techniques can be applied using R:
• Vector autoregressions (VARs). We focus on using VARs for forecasting. Another branch of the
literature is concerned with so-called Structural VARs which are, however, beyond the scope of
this chapter.
• Multiperiod forecasts. This includes a discussion of iterated and direct (multivariate) forecasts.
• The DF-GLS test, a modification of the ADF test that has more power than the latter when the
series has deterministic components and is close to being nonstationarity.
• Cointegration analysis with an application to short- and long-term interest rates. We demonstrate
how to estimate a vector error correction model.
• Autoregressive conditional heteroskedasticity (ARCH) models. We show how a simple generalized
ARCH (GARCH) model can be helpful in quantifying the risk associated with investing in the
stock market in terms of estimation and forecasting of the volatility of asset returns.
To reproduce the code examples, install the R packages listed below and make sure that the subsequent
code chunk executes without any errors.
• AER (Kleiber and Zeileis, 2008b),
• dynlm (Zeileis, 2019),
• fGarch (Wuertz et al., 2023),
• quantmod (Ryan and Ulrich, 2023),
• readxl (Wickham and Bryan, 2023),
• scales (Wickham and Seidel, 2022),
• vars (Pfaff, 2023).
library(AER)
library(readxl)
library(dynlm)
library(vars)
library(quantmod)
library(scales)
library(fGarch)
382

<!-- p.384 -->
CHAPTER 16. ADDITIONAL TOPICS IN TIME SERIES REGRESSION
383
16.1
Vector Autoregressions
A Vector autoregressive (VAR) model is useful when one is interested in predicting multiple time
series variables using a single model. At its core, the VAR model is an extension of the univariate
autoregressive model we have dealt with in Chapters 14 and 15. Key Concept 16.1 summarizes the
essentials of VAR.
Key Concept 16.1
Vector Autoregressions
The vector autoregression (VAR) model extends the idea of univariate autoregression to k time
series regressions, where the lagged values of all k series appear as regressors. Put differently, in
a VAR model we regress a vector of time series variables on lagged vectors of these variables.
As for AR(p) models, the lag order is denoted by p so the VAR(p) model of two variables Xt
and Yt (k = 2) is given by the equations
Yt = β10 + β11Yt−1 + · · · + β1pYt−p + γ11Xt−1 + · · · + γ1pXt−p + u1t,
Xt = β20 + β21Yt−1 + · · · + β2pYt−p + γ21Xt−1 + · · · + γ2pXt−p + u2t.
The βs and γs can be estimated using OLS on each equation. The assumptions for VARs are
the time series assumptions presented in Key Concept 14.6 applied to each of the equations.
It is straightforward to estimate VAR models in R. A feasible approach is to simply use lm()
for estimation of the individual equations. Furthermore, the R package vars provides standard
tools for estimation, diagnostic testing and prediction using this type of models.
When the assumptions of Key Concept 16.1 hold, the OLS estimators of the VAR coefficients are
consistent and jointly normal in large samples so that the usual inferential methods such as confidence
intervals and t-statistics can be used.
The structure of VARs also allows to jointly test restrictions across multiple equations. For instance,
it may be of interest to test whether the coefficients on all regressors of the lag p are zero. This
corresponds to testing the null that the lag order p −1 is correct. Large sample joint normality of
the coefficient estimates is convenient because it implies that we may simply use an F-test for this
testing problem. The explicit formula for such a test statistic is rather complicated but fortunately
such computations are easily done using the R functions we work with in this chapter. Another way
to determine optimal lag lengths are information criteria like the BIC which we have introduced for
univariate time series regressions in Chapter 14.6. Just as in the case of a single equation, for a multiple
equation model we choose the specification which has the smallest BIC(p), where
BIC(p) = log
h
det(bΣu)
i
+ k(kp + 1)log(T)
T
,
with bΣu denoting the estimate of the k × k covariance matrix of the VAR errors and det(·) denotes the
determinant.
As for univariate distributed lag models, one should think carefully about variables to include in a
VAR, as adding unrelated variables reduces the forecast accuracy by increasing the estimation error.
This is particularly important because the number of parameters to be estimated grows qudratically
to the number of variables modeled by the VAR. In the application below we shall see that economic
theory and empirical evidence are helpful for this decision.
