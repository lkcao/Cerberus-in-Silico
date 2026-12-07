# Estimation of Dynamic Causal Effects > The Orange Juice Data

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 360-364. Cite as [ITER/100_the_orange_juice_data.md p.N].

<!-- p.360 -->
Chapter 15
Estimation of Dynamic Causal
Effects
It sometimes is of interest to know the size of current and future reaction of Y to a change in X. This
is called the dynamic causal effect on Y of a change in X. In this Chapter we discuss how to estimate
dynamic causal effects in R applications, where we investigate the dynamic effect of cold weather in
Florida on the price of orange juice concentrate.
The discussion covers:
• estimation of distributed lag models,
• heteroskedasticity- and autocorrelation-consistent (HAC) standard errors,
• generalized least squares (GLS) estimation of ADL models.
To reproduce code examples, install the R packages listed below beforehand and make sure that the
subsequent code chunk executes without any errors.
• AER (Kleiber and Zeileis, 2008b),
• dynlm (Zeileis, 2019),
• nlme (Pinheiro et al., 2023),
• orcutt (Stefano et al., 2018),
• quantmod (Ryan and Ulrich, 2023),
• stargazer (Hlavac, 2022).
library(AER)
library(quantmod)
library(dynlm)
library(orcutt)
library(nlme)
library(stargazer)
15.1
The Orange Juice Data
The largest cultivation region for oranges in the U.S. is located in Florida which usually has ideal
climate for the fruit growth. It thus is the source of almost all frozen juice concentrate produced in
the country. However, from time to time and depending on their severeness, cold snaps cause a loss of
harvests such that the supply of oranges decreases and consequently the price of frozen juice concentrate
rises. The timing of the price increases is complicated: a cut in today’s supply of concentrate influences
359

<!-- p.361 -->
CHAPTER 15. ESTIMATION OF DYNAMIC CAUSAL EFFECTS
360
not just today’s price but also future prices because supply in future periods will decrease, too. Clearly,
the magnitude of today’s and future prices increases due to freeze is an empirical question that can be
investigated using a distributed lag model — a time series model that relates price changes to weather
conditions.
To begin with the analysis, we reproduce Figure 15.1 of the book which displays plots of the price index
for frozen concentrated orange juice, percentage changes in the price as well as monthly freezing degree
days in Orlando, the center of Florida’s orange-growing region.
# load the frozen orange juice data set
data("FrozenJuice")
# compute the price index for frozen concentrated juice
FOJCPI <- FrozenJuice[, "price"]/FrozenJuice[, "ppi"]
FOJC_pctc <- 100 * diff(log(FOJCPI))
FDD <- FrozenJuice[, "fdd"]
# convert series to xts objects
FOJCPI_xts <- as.xts(FOJCPI)
FDD_xts <- as.xts(FrozenJuice[, 3])
# Plot orange juice price index
plot(as.zoo(FOJCPI),
col = "steelblue",
lwd = 2,
xlab = "Date",
ylab = "Price index",
main = "Frozen Concentrated Orange Juice")
1950
1960
1970
1980
1990
2000
0.8
1.2
1.6
2.0
Date
Price index
Frozen Concentrated Orange Juice
# divide plotting area
par(mfrow = c(2, 1))
# Plot percentage changes in prices
plot(as.zoo(FOJC_pctc),
col = "steelblue",

<!-- p.362 -->
CHAPTER 15. ESTIMATION OF DYNAMIC CAUSAL EFFECTS
361
lwd = 2,
xlab = "Date",
ylab = "Percent",
cex.main=0.8,
main = "Monthly Changes in the Price of Frozen Conentrated Orange Juice")
# plot freezing degree days
plot(as.zoo(FDD),
col = "steelblue",
lwd = 2,
xlab = "Date",
ylab = "Freezing degree days",
cex.main=0.8,
main = "Monthly Freezing Degree Days in Orlando, FL")
1950
1960
1970
1980
1990
2000
−30
−10
10
30
Date
Percent
Monthly Changes in the Price of Frozen Conentrated Orange Juice
1950
1960
1970
1980
1990
2000
0
10
20
30
Date
Freezing degree days
Monthly Freezing Degree Days in Orlando, FL

<!-- p.363 -->
CHAPTER 15. ESTIMATION OF DYNAMIC CAUSAL EFFECTS
362
Periods with a high amount of freezing degree days are followed by large month-to-month price changes.
These coinciding movements motivate a simple regression of price changes (%ChgOJCt) on freezing
degree days (FDDt) to estimate the effect of an additional freezing degree day on the price in the
current month. For this, as for all other regressions in this chapter, we use T = 611 observations
(January 1950 to December 2000).
# simple regression of percentage changes on freezing degree days
orange_SR <- dynlm(FOJC_pctc ~ FDD)
coeftest(orange_SR, vcov. = vcovHAC)
#>
#> t test of coefficients:
#>
#>
Estimate Std. Error t value
Pr(>|t|)
#> (Intercept) -0.42095
0.18683 -2.2531 0.0246064 *
#> FDD
0.46724
0.13385
3.4906 0.0005167 ***
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
Notice that the standard errors are computed using a “HAC” estimator of the variance-covariance
matrix, see Chapter 14.5 for a discussion of this estimator.
\
%ChgOJCt = −0.42
(0.19) + 0.47
(0.13)FDDt.
The estimated coefficient on FDDt has the following interpretation: an additional freezing degree day
in month t leads to a price increase 0f 0.47 percentage points in the same month.
To consider effects of cold snaps on the orange juice price over the subsequent periods, we include
lagged values of FDDt in our model which leads to a distributed lag regression model. We estimate a
specification using a contemporaneous and six lagged values of FDDt as regressors.
# distributed lag model with 6 lags of freezing degree days
orange_DLM <- dynlm(FOJC_pctc ~ FDD + L(FDD, 1:6))
coeftest(orange_DLM, vcov. = vcovHAC)
#>
#> t test of coefficients:
#>
#>
Estimate Std. Error t value
Pr(>|t|)
#> (Intercept)
-0.692961
0.212445 -3.2618 0.0011700 **
#> FDD
0.471433
0.135195
3.4871 0.0005242 ***
#> L(FDD, 1:6)1
0.145021
0.081557
1.7782 0.0758853 .
#> L(FDD, 1:6)2
0.058364
0.058911
0.9907 0.3222318
#> L(FDD, 1:6)3
0.074166
0.047143
1.5732 0.1162007
#> L(FDD, 1:6)4
0.036304
0.029335
1.2376 0.2163670
#> L(FDD, 1:6)5
0.048756
0.031370
1.5543 0.1206535
#> L(FDD, 1:6)6
0.050246
0.045129
1.1134 0.2659919
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
As the result we obtain

<!-- p.364 -->
CHAPTER 15. ESTIMATION OF DYNAMIC CAUSAL EFFECTS
363
\
%ChgOJCt = −0.69
(0.21) + 0.47
(0.14)FDDt + 0.15
(0.08)FDDt−1 + 0.06
(0.06)FDDt−2 + 0.07
(0.05)FDDt−3
+ 0.04
(0.03)FDDt−4 + 0.05
(0.03)FDDt−5 + 0.05
(0.05)FDDt−6,
(15.1)
where the coefficient on FDDt−1 estimates the price increase in period t caused by an additional
freezing degree day in the preceding month, the coefficient on FDDt−2 estimates the effect of an
additional freezing degree day two month ago and so on. Consequently, the coefficients in (15.1) can
be interpreted as price changes in current and future periods due to an unit increase in the current
month’s freezing degree days.
15.2
Dynamic Causal Effects
This section of the book describes the general idea of a dynamic causal effect and how the concept of a
randomized controlled experiment can be translated to time series applications, using several examples.
In general, for empirical attempts to measure a dynamic causal effect, the assumptions of stationarity
(see Key Concept 14.5) and exogeneity must hold. In time series applications up until here we have
assumed that the model error term has conditional mean zero given current and past values of the
regressors. For estimation of a dynamic causal effect using a distributed lag model, assuming a stronger
form termed strict exogeneity may be useful. Strict exogeneity states that the error term has mean
zero conditional on past, present and future values of the independent variables.
The two concepts of exogeneity and the distributed lag model are summarized in Key Concept 15.1.
