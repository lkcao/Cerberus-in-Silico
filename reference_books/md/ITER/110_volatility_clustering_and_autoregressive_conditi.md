# Additional Topics in Time Series Regression > Volatility Clustering and Autoregressive Conditional Heteroskedasticity

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 402-408. Cite as [ITER/110_volatility_clustering_and_autoregressive_conditi.md p.N].

<!-- p.402 -->
CHAPTER 16. ADDITIONAL TOPICS IN TIME SERIES REGRESSION
401
16.4
Volatility Clustering and Autoregressive Conditional Het-
eroskedasticity
Financial time series often exhibit a behavior that is known as volatility clustering: the volatility
changes over time and its degree shows a tendency to persist, i.e., there are periods of low volatility and
periods where volatility is high. Econometricians call this autoregressive conditional heteroskedasticity.
Conditional heteroskedasticity is an interesting property because it can be exploited for forecasting the
variance of future periods.
As an example, we consider daily changes in the Whilshire 5000 stock index. The data is available for
download at the Federal Reserve Economic Data Base. For consistency with the book we download
data from 1989-29-12 to 2013-12-31 (choosing this somewhat larger time span is necessary since later
on we will be working with daily changes of the series).
The following code chunk shows how to format the data and how to reproduce Figure 16.3 of the book.
# import data on the Wilshire 5000 index
W5000 <- read.csv2("data/Wilshire5000.csv",
stringsAsFactors = F,
header = T,
sep = ",",
na.strings = ".")
# transform the columns
W5000$DATE <- as.Date(W5000$DATE)
W5000$WILL5000INDFC <- as.numeric(W5000$WILL5000INDFC)
# remove NAs
W5000 <- na.omit(W5000)
# compute daily percentage changes
W5000_PC <- data.frame("Date" = W5000$DATE,
"Value" = as.numeric(Delt(W5000$WILL5000INDFC) * 100))
W5000_PC <- na.omit(W5000_PC)
# plot percentage changes
plot(W5000_PC,
ylab = "Percent",
main = "Daily Percentage Changes",
type=
"l",
col =
"steelblue",
lwd =
0.5)
# add horizontal line at y = 0
abline(0, 0)
The series of daily percentage changes in the Wilshire index seems to randomly fluctuate around zero,
meaning there is little autocorrelation. This is confirmed by a plot of the sample autocorrelation
function.
# plot sample autocorrelation of daily percentage changes
acf(W5000_PC$Value, main = "Wilshire 5000 Series")
In Figure 16.2 we see that autocorrelations are rather weak so that it is difficult to predict future

<!-- p.403 -->
CHAPTER 16. ADDITIONAL TOPICS IN TIME SERIES REGRESSION
402
1990
1995
2000
2005
2010
−5
0
5
10
Daily Percentage Changes
Date
Percent
Figure 16.1: Daily Percentage Returns in the Wilshire 5000 Index
outcomes using, e.g., an AR model.
However, there is visual evidence in 16.1 that the series of returns exhibits conditional heteroskedasticity
since we observe volatility clustering. For some applications it is useful to measure and forecast these
patterns. This can be done using models which assume that the volatility can be described by an
autoregressive process.
ARCH and GARCH Models
Consider
Yt = β0 + β1Yt−1 + γ1Xt−1 + ut,
an ADL(1,1) regression model. The econometrician Robert Engle (1982) proposed to model σ2
t =
V ar(ut|ut−1, ut−2, . . .), the conditional variance of the error ut given its past, by an order p distributed
lag model,
σ2
t = α0 + α1u2
t−1 + α2u2
t−2 + · · · + αpu2
t−p,
(16.1)
called the autoregressive conditional heteroskedasticity (ARCH) model of order p, or short ARCH(p)2.
We assume α0 > 0 and α1, . . . , αp ≥0 to ensure a positive variance σ2
t > 0. The general idea is apparent
from the model structure: positive coefficients α0, α1, . . . , αp imply that recent large squared errors
lead to a large variance, and thus large squared errors, in the current period.
The generalized ARCH (GARCH) model, developed by Tim Bollerslev (1986), is an extension of the
ARCH model, where σ2
t is allowed to depend on its own lags and lags of the squared error term. The
GARCH(p,q) model is given by
σ2
t = α0 + α1u2
t−1 + α2u2
t−2 + · · · + αpu2
t−p + ϕ1σ2
t−1 + · · · + ϕpσ2
t−q.
(16.2)
The GARCH model is an ADL(p,q) model and thus can provide more parsimonious parameterizations
than the ARCH model (see the discussion in Appendix 15.2 of the book).
2Although we introduce the ARCH model as a component in an ADL(1,1) model, it can be used for modelling the
conditional zero-mean error term of any time series model.

<!-- p.404 -->
CHAPTER 16. ADDITIONAL TOPICS IN TIME SERIES REGRESSION
403
0
10
20
30
0.0
0.4
0.8
Lag
ACF
Wilshire 5000 Series
Figure 16.2: Autocorrelation in Daily Price Changes of W5000 Index
Application to Stock Price Volatility
Maximum likelihood estimates of ARCH and GARCH models are efficient and have normal distributions
in large samples, such that the usual methods for conducting inference about the unknown parameters
can be applied. The R package fGarch is a collection of functions for analyzing and modelling the
heteroskedastic behavior in time series models.
The following application reproduces the results
presented in Chapter 16.5 of the book by means of the function garchFit(). This function is somewhat
sophisticated.
It allows for different specifications of the optimization procedure, different error
distributions and much more (use ?GarchFit for a detailed description of the arguments). In particular,
the reported standard errors by garchFit() are robust.
The GARCH(1,1) model of daily changes in the Wilshire 5000 index we estimate is given by
Rt = β0 + ut , ut ∼N(0, σ2
t ),
(16.3)
σ2
t = α0 + α1u2
t−1 + ϕ1σ2
t−1
(16.4)
where Rt is the percentage change in period t. β0, α0, α1 and ϕ1 are unknown coefficients and ut is an
error term with conditional mean zero. We do not include any lagged predictors in the equation of Rt
because the daily changes in the Wilshire 5000 index reflect daily stock returns which are essentially
unpredictable. Note that ut is assumed to be normally distributed and the variance σ2
t depends on t as
it follows the GARCH(1,1) recursion (16.4).
It is straightforward to estimate this model using garchFit().
# estimate GARCH(1,1) model of daily percentage changes
GARCH_Wilshire <- garchFit(data = W5000_PC$Value, trace = F)
We obtain
bRt = 0.068
(0.010),
(16.5)
bσ2
t = 0.011
(0.002) + 0.081
(0.007)u2
t−1 + 0.909
(0.008)σ2
t−1,
(16.6)

<!-- p.405 -->
CHAPTER 16. ADDITIONAL TOPICS IN TIME SERIES REGRESSION
404
so the coefficients on u2
t−1 and σ2
t−1 are statistically significant at any common level of significance.
One can show that the persistence of movements in σ2
t is determined by the sum of both coefficients,
which is 0.99 here. This indicates that movements in the conditional variance are highly persistent,
implying long-lasting periods of high volatility which is consistent with the visual evidence for volatility
clustering presented above.
The estimated conditional variance bσ2
t can be computed by plugging the residuals from (16.5) into
equation (16.6). This is performed automatically by garchFit(), so to obtain the estimated conditional
standard deviations bσt we only have to read out the values from GARCH_Wilshire by appending
\@sigma.t.
Using the bσt we plot bands of ± one conditional standard deviation along with deviations of the series
of daily percentage changes in the Wilshire 5000 index from its mean. The following code chunk
reproduces Figure 16.4 of the book.
# compute deviations of the percentage changes from their mean
dev_mean_W5000_PC <- W5000_PC$Value - GARCH_Wilshire@fit$coef[1]
# plot deviation of percentage changes from mean
plot(W5000_PC$Date, dev_mean_W5000_PC,
type = "l",
col = "steelblue",
ylab = "Percent",
xlab = "Date",
main = "Estimated Bands of +- One Conditional Standard Deviation",
cex.main=0.8,
lwd = 0.2)
# add horizontal line at y = 0
abline(0, 0)
# add GARCH(1,1) confidence bands (one standard deviation) to the plot
lines(W5000_PC$Date,
GARCH_Wilshire@fit$coef[1] + GARCH_Wilshire@sigma.t,
col = "darkred",
lwd = 0.5)
lines(W5000_PC$Date,
GARCH_Wilshire@fit$coef[1] - GARCH_Wilshire@sigma.t,
col = "darkred",
lwd = 0.5)

<!-- p.406 -->
CHAPTER 16. ADDITIONAL TOPICS IN TIME SERIES REGRESSION
405
1990
1995
2000
2005
2010
−10
−5
0
5
10
Estimated Bands of +− One Conditional Standard Deviation
Date
Percent
The bands of the estimated conditional standard deviations track the observed heteroskedasticity in
the series of daily changes of the Wilshire 5000 index quite well. This is useful for quantifying the
time-varying volatility and the resulting risk for investors holding stocks summarized by the index.
Furthermore, this GARCH model may also be used to produce forecast intervals whose widths depend
on the volatility of the most recent periods.
Summary
• We have discussed how vector autoregressions are conveniently estimated and used for forecasting
in R by means of functions from the vars package.
• The package urca supplies advanced methods for unit root and cointegration analysis like the
DF-GLS and the EG-ADF tests. In an application we have found evidence that 3-months and
10-year interest rates have a common stochastic trend (that is, they are cointegrated) and thus
can be modeled using a vector error correction model.
• Furthermore, we have introduced the concept of volatility clustering and demonstrated how
the function garchFit() from the package fGarch can be employed to estimate a GARCH(1,1)
model of the conditional heteroskedasticity inherent to returns of the Wilshire 5000 stock index.

<!-- p.407 -->
Bibliography
Allaire, J., Xie, Y., Dervieux, C., McPherson, J., Luraschi, J., Ushey, K., Atkins, A., Wickham, H.,
Cheng, J., Chang, W., and Iannone, R. (2023). rmarkdown: Dynamic Documents for R.
Bollerslev, T. (1986). Generalized Autoregressive Conditional Heteroskedasticity. Journal of Economet-
rics, 31(3):307–327.
Card, D. and Krueger, A. B. (1994). Minimum Wages and Employment: A Case Study of the Fast-Food
Industry in New Jersey and Pennsylvania. The American Economic Review, 84(4):772–793.
Chow, G. C. (1960).
Tests of Equality Between Sets of Coefficients in Two Linear Regressions.
Econometrica, 28(3):591–605.
Cochrane, D. and Orcutt, G. H. (1949). Application of Least Squares Regression to Relationships
Containing Auto-Correlated Error Terms. Journal of the American Statistical Association, 44(245):32–
61.
Croissant, Y., Millo, G., and Tappe, K. (2023). plm: Linear Models for Panel Data.
Dickey, D. A. and Fuller, W. A. (1979). Distribution of the Estimators for Autoregressive Time Series
with a Unit Root. Journal of the American Statistical Association, 74(366):pp. 427–431.
Elliott, G., Rothenberg, T. J., and Stock, J. H. (1996). Efficient Tests for an Autoregressive Unit Root.
Econometrica, 64(4):813–836.
Engle, R. (1982). Autoregressive conditional heteroscedasticity with estimates of the variance of united
kingdom inflation. Econometrica, 50(4):987–1007.
Engle, R. and Granger, C. (1987). Co-integration and Error Correction: Representation, Estimation
and Testing. Econometrica, 55(2):251–76.
Genz, A., Bretz, F., Miwa, T., Mi, X., and Hothorn, T. (2023). mvtnorm: Multivariate Normal and t
Distributions.
Granger, C. (1969). Investigating Causal Relations by Econometric Models and Cross-Spectral Methods.
Econometrica, 37:424–438.
Heiss, F. (2016). Using R for Introductory Econometrics. CreateSpace Independent Publishing Platform.
Hlavac, M. (2022). stargazer: Well-Formatted Regression and Summary Statistics Tables. Social Policy
Institute, Bratislava, Slovakia. R package version 5.2.3.
Hyndman, R., Athanasopoulos, G., Bergmeir, C., Caceres, G., Chhay, L., Kuroptev, K., O’Hara-Wild,
M., Petropoulos, F., Razbash, S., Wang, E., and Yasmeen, F. (2023). forecast: Forecasting Functions
for Time Series and Linear Models.
Kleiber, C. and Zeileis, A. (2008a). Applied Econometrics with R. Springer.
406

<!-- p.408 -->
BIBLIOGRAPHY
407
Kleiber, C. and Zeileis, A. (2008b). Applied Econometrics with R. Springer-Verlag, New York. ISBN
978-0-387-77316-2.
MacKinnon, J. G. and White, H. (1985). Some heteroskedasticity-consistent covariance matrix estimators
with improved finite sample properties. Journal of Econometrics, 29(3):305–325.
Newey, W. K. and West, K. D. (1987). A Simple, Positive Semi-definite, Heteroskedasticity and
Autocorrelation Consistent Covariance Matrix. Econometrica, 55:703–08.
Pfaff, B. (2008). Analysis of Integrated and Cointegrated Time Series with R. Springer, New York,
second edition. ISBN 0-387-27960-1.
Pfaff, B. (2023). vars: VAR Modelling.
Pinheiro, J., Bates, D., and R Core Team (2023). nlme: Linear and Nonlinear Mixed Effects Models.
Quandt, R. E. (1960). Tests of the Hypothesis That a Linear Regression System Obeys Two Separate
Regimes. Journal of the American Statistical Association, 55(290):324–330.
R Core Team (2023). R: A Language and Environment for Statistical Computing. R Foundation for
Statistical Computing, Vienna, Austria.
Ripley, B. (2023). MASS: Support Functions and Datasets for Venables and Ripley’s MASS.
Ryan, J. A. and Ulrich, J. M. (2023). quantmod: Quantitative Financial Modelling Framework.
Stefano, S., Quartagno, M., Tamburini, M., and Robinson, D. (2018). orcutt: Estimate Procedure in
Case of First Order Autocorrelation.
Stigler, M. and Quast, B. (2022). rddtools: Toolbox for Regression Discontinuity Design (RDD).
Stock, J. and Watson, M. (2015). Introduction to Econometrics, Third Update, Global Edition. Pearson
Education Limited.
Venables, W. N. and Smith, D. M. (2010). An Introduction to R.
White, H. (1980). A Heteroskedasticity-Consistent Covariance Matrix Estimator and a Direct Test for
Heteroskedasticity. Econometrica, 48(4):pp. 817–838.
Wickham, H. and Bryan, J. (2023). readxl: Read Excel Files.
Wickham, H., François, R., Henry, L., Müller, K., and Vaughan, D. (2023a). dplyr: A Grammar of
Data Manipulation.
Wickham, H. and Seidel, D. (2022). scales: Scale Functions for Visualization.
Wickham, H., Vaughan, D., and Girlich, M. (2023b). tidyr: Tidy Messy Data.
Wooldridge, J. (2016). Introductory Econometrics. Cengage Learning, sixth edition.
Wuertz, D., Chalabi, Y., Setz, T., Maechler, M., and Boshnakov, G. N. (2023). fGarch: Rmetrics -
Autoregressive Conditional Heteroskedastic Modelling.
Xie, Y. (2023a). bookdown: Authoring Books and Technical Documents with R Markdown.
Xie, Y. (2023b). knitr: A General-Purpose Package for Dynamic Report Generation in R.
Zeileis, A. (2019). dynlm: Dynamic Linear Regression. R package version 0.3-6.
