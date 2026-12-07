# Introduction to Time Series Regression and Forecasting > Time Series Data and Serial Correlation

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 311-318. Cite as [ITER/091_time_series_data_and_serial_correlation.md p.N].

<!-- p.311 -->
CHAPTER 14. INTRODUCTION TO TIME SERIES REGRESSION AND FORECASTING
310
Please verify that the following code chunk runs on your machine without any errors.
library(AER)
library(dynlm)
library(forecast)
library(readxl)
library(stargazer)
library(scales)
library(quantmod)
library(urca)
14.1
Using Regression Models for Forecasting
What is the difference between estimating models for assessment of causal effects and forecasting?
Consider again the simple example of estimating the causal effect of the student-teacher ratio on test
scores introduced in Chapter 4.
library(AER)
data(CASchools)
CASchools$STR <- CASchools$students/CASchools$teachers
CASchools$score <- (CASchools$read + CASchools$math)/2
mod <- lm(score ~ STR, data = CASchools)
mod
#>
#> Call:
#> lm(formula = score ~ STR, data = CASchools)
#>
#> Coefficients:
#> (Intercept)
STR
#>
698.93
-2.28
As has been stressed in Chapter 6, the estimate of the coefficient on the student-teacher ratio does
not have a causal interpretation due to omitted variable bias. However, in terms of deciding which
school to send her child to, it might nevertheless be appealing for a parent to use mod for forecasting
test scores in schooling districts where no public data on scores are available.
As an example, assume that the average class in a district has 25 students. This is not a perfect forecast
but the following one-liner might be helpful for the parent to decide.
predict(mod, newdata = data.frame("STR" = 25))
#>
1
#> 641.9377
In a time series context, the parent could use data on present and past years test scores to forecast
next year’s test scores — a typical application for an autoregressive model.
14.2
Time Series Data and Serial Correlation
GDP is commonly defined as the total value of goods and services produced during a given time period.
The dataset us_macro_quarterly.xlsx, provided by the authors, can be downloaded here. It contains
quarterly data on U.S. real GDP (i.e., inflation-adjusted) from 1947 to 2004.

<!-- p.312 -->
CHAPTER 14. INTRODUCTION TO TIME SERIES REGRESSION AND FORECASTING
311
As before, a good starting point is to plot the data. The package quantmod provides some convenient
functions for plotting and computing with time series data. We also load the package readxl to read
the data into R.
# attach the package 'quantmod'
library(quantmod)
library(readxl)
We begin by importing the data set.
# load US macroeconomic data
USMacroSWQ <- read_xlsx("Data/us_macro_quarterly.xlsx",
sheet = 1,
col_types = c("text", rep("numeric", 9)))
# format date column
USMacroSWQ$...1 <- as.yearqtr(USMacroSWQ$...1, format = "%Y:0%q")
# adjust column names
colnames(USMacroSWQ) <- c("Date", "GDPC96", "JAPAN_IP", "PCECTPI",
"GS10", "GS1", "TB3MS", "UNRATE", "EXUSUK", "CPIAUCSL")
The first column of us_macro_quarterly.xlsx contains text and the remaining ones are numeric. Using
col_types = c("text", rep("numeric", 9)), we instruct read_xlsx() to consider this format when
importing the data.
It is useful to work with time-series objects that keep track of the frequency of the data and are
extensible. In what follows we will use objects of the class xts, see ?xts. Since the data in USMacroSWQ
are in quarterly frequency we convert the first column to yearqtr format before generating the xts
object GDP.
# GDP series as xts object
GDP <- xts(USMacroSWQ$GDPC96, USMacroSWQ$Date)["1960::2013"]
# GDP growth series as xts object
GDPGrowth <- xts(400 * log(GDP/lag(GDP)))
The following code chunks reproduce Figure 14.1 of the book.
# reproduce Figure 14.1 (a) of the book
plot(log(as.zoo(GDP)),
col = "steelblue",
lwd = 2,
ylab = "Logarithm",
xlab = "Date",
main = "U.S. Quarterly Real GDP")

<!-- p.313 -->
CHAPTER 14. INTRODUCTION TO TIME SERIES REGRESSION AND FORECASTING
312
1960
1970
1980
1990
2000
2010
8.0
8.5
9.0
9.5
Date
Logarithm
U.S. Quarterly Real GDP
# reproduce Figure 14.1 (b) of the book
plot(as.zoo(GDPGrowth),
col = "steelblue",
lwd = 2,
ylab = "Logarithm",
xlab = "Date",
main = "U.S. Real GDP Growth Rates")
1960
1970
1980
1990
2000
2010
−5
0
5
10
15
Date
Logarithm
U.S. Real GDP Growth Rates
Notation, Lags, Differences, Logarithms and Growth Rates
For observations of a variable Y recorded over time, Yt denotes the value observed at time t. The
period between two sequential observations Yt and Yt−1 is a unit of time: hours, days, weeks, months,
quarters, years, etc. Key Concept 14.1 introduces the essential terminology and notation for time series
data we use in the subsequent sections.

<!-- p.314 -->
CHAPTER 14. INTRODUCTION TO TIME SERIES REGRESSION AND FORECASTING
313
Key Concept 14.1
Lags, First Differences, Logarithms and Growth Rates
• Previous values of a time series are called lags. The first lag of Yt is Yt−1. The jth lag
of Yt is Yt−j. In R, lags of univariate or multivariate time series objects are conveniently
computed by lag(), see ?lag.
• Sometimes we work with differenced series. The first difference of a series is ∆Yt = Yt−Yt−1,
the difference between periods t and t−1. If Y is a time series, the series of first differences
is computed as diff(Y).
• It may be convenient to work with the first difference in logarithms of a series. We
denote this by ∆log(Yt) = log(Yt) −log(Yt−1). For a time series Y, this is obtained using
log(Y/lag(Y)).
• 100∆log(Yt) is an approximation for the percentage change between Yt and Yt−1.
The definitions made in Key Concept 14.1 are useful because of two properties that are common to
many economic time series:
• Exponential growth: some economic series grow approximately exponentially such that their
logarithm is approximately linear.
• The standard deviation of many economic time series is approximately proportional to their level.
Therefore, the standard deviation of the logarithm of such a series is approximately constant.
Furthermore, it is common to report growth rates in macroeconomic series which is why log-differences
are often used.
Table 14.1 of the book presents the quarterly U.S. GDP time series, its logarithm, the annualized
growth rate and the first lag of the annualized growth rate series for the period 2012:Q1 - 2013:Q1. The
following simple function can be used to compute these quantities for a quarterly time series series.
# compute logarithms, annual growth rates and 1st lag of growth rates
quants <- function(series) {
s <- series
return(
data.frame("Level" = s,
"Logarithm" = log(s),
"AnnualGrowthRate" = 400 * log(s / lag(s)),
"1stLagAnnualGrowthRate" = lag(400 * log(s / lag(s))))
)
}
The annual growth rate is computed using the approximation
AnnualGrowthYt = 400 · ∆log(Yt)
since 100 · ∆log(Yt), is an approximation of the quarterly percentage changes, see Key Concept 14.1.
We call quants() on observations for the period 2011:Q3 - 2013:Q1.
# obtain a data.frame with level, logarithm, annual growth rate and its 1st lag of GDP
quants(GDP["2011-07::2013-01"])
#>
Level Logarithm AnnualGrowthRate X1stLagAnnualGrowthRate
#> 2011 Q3 15062.14
9.619940
NA
NA
#> 2011 Q4 15242.14
9.631819
4.7518062
NA
#> 2012 Q1 15381.56
9.640925
3.6422231
4.7518062

<!-- p.315 -->
CHAPTER 14. INTRODUCTION TO TIME SERIES REGRESSION AND FORECASTING
314
#> 2012 Q2 15427.67
9.643918
1.1972004
3.6422231
#> 2012 Q3 15533.99
9.650785
2.7470216
1.1972004
#> 2012 Q4 15539.63
9.651149
0.1452808
2.7470216
#> 2013 Q1 15583.95
9.653997
1.1392015
0.1452808
Autocorrelation
Observations of a time series are typically correlated. This type of correlation is called autocorrelation
or serial correlation. Key Concept 14.2 summarizes the concepts of population autocovariance and
population autocorrelation and shows how to compute their sample equivalents.
Key Concept 14.2
Autocorrelation and Autocovariance
The covariance between Yt and its jth lag, Yt−j, is called the jth autocovariance of the series Yt.
The jth autocorrelation coefficient, also called the serial correlation coefficient, measures the
correlation between Yt and Yt−j. We thus have
jthautocovariance = Cov(Yt, Yt−j),
jthautocorrelation = ρj = ρYt,Yt−j =
Cov(Yt, Yt−j)
p
V ar(Yt)V ar(Yt−j)
.
Population autocovariance and population autocorrelation can be estimated by
\
Cov(Yt, Yt−j),
the sample autocovariance, and bρj, the sample autocorrelation:
\
Cov(Yt, Yt−j) = 1
T
T
X
t=j+1
(Yt −Y j+1:T )(Yt−j −Y 1:T −j),
bρj =
\
Cov(Yt, Yt−j)
\
V ar(Yt)
.
Y j+1:T denotes the average of Yj+1, Y j + 2, . . . , YT .
In R the function acf() from the package stats computes the sample autocovariance or the
sample autocorrelation function.
Using acf() it is straightforward to compute the first four sample autocorrelations of the series
GDPGrowth.
acf(na.omit(GDPGrowth), lag.max = 4, plot = F)
#>
#> Autocorrelations of series 'na.omit(GDPGrowth)', by lag
#>
#>
0.00
0.25
0.50
0.75
1.00
#> 1.000 0.352 0.273 0.114 0.106
This is the evidence that there is mild positive autocorrelation in the growth of GDP: if GDP grows
faster than average in one period, there is a tendency for it to grow faster than average in the following
periods.

<!-- p.316 -->
CHAPTER 14. INTRODUCTION TO TIME SERIES REGRESSION AND FORECASTING
315
Other Examples of Economic Time Series
Figure 14.2 of the book presents four plots: the U.S. unemployment rate, the U.S. Dollar / British
Pound exchange rate, the logarithm of the Japanese industrial production index as well as daily changes
in the Wilshire 5000 stock price index, a financial time series. The next code chunk reproduces the plots
of the three macroeconomic series and adds percentage changes in the daily values of the New York
Stock Exchange Composite index as a fourth one (the data set NYSESW comes with the AER package).
# define series as xts objects
USUnemp <- xts(USMacroSWQ$UNRATE, USMacroSWQ$Date)["1960::2013"]
DollarPoundFX <- xts(USMacroSWQ$EXUSUK, USMacroSWQ$Date)["1960::2013"]
JPIndProd <- xts(log(USMacroSWQ$JAPAN_IP), USMacroSWQ$Date)["1960::2013"]
# attach NYSESW data
data("NYSESW")
NYSESW <- xts(Delt(NYSESW))
# divide plotting area into 2x2 matrix
par(mfrow = c(2, 2))
# plot the series
plot(as.zoo(USUnemp),
col = "steelblue",
lwd = 2,
ylab = "Percent",
xlab = "Date",
main = "US Unemployment Rate",
cex.main = 0.8)
plot(as.zoo(DollarPoundFX),
col = "steelblue",
lwd = 2,
ylab = "Dollar per pound",
xlab = "Date",
main = "U.S. Dollar / B. Pound Exchange Rate",
cex.main = 0.8)
plot(as.zoo(JPIndProd),
col = "steelblue",
lwd = 2,
ylab = "Logarithm",
xlab = "Date",
main = "Japanese Industrial Production",
cex.main = 0.8)
plot(as.zoo(NYSESW),
col = "steelblue",
lwd = 2,
ylab = "Percent per Day",
xlab = "Date",
main = "New York Stock Exchange Composite Index",

<!-- p.317 -->
CHAPTER 14. INTRODUCTION TO TIME SERIES REGRESSION AND FORECASTING
316
cex.main = 0.8)
1960
1980
2000
4
6
8
10
Date
Percent
US Unemployment Rate
1960
1980
2000
1.5
2.0
2.5
Date
Dollar per pound
U.S. Dollar / B. Pound Exchange Rate
1960
1980
2000
2.5
3.5
4.5
Date
Logarithm
Japanese Industrial Production
1990
1995
2000
2005
−0.06
0.00
0.04
Date
Percent per Day
New York Stock Exchange Composite Index
The series show quite different characteristics. The unemployment rate increases during recessions and
declines during economic recoveries and growth. The Dollar/Pound exchange rates shows a deterministic
pattern until the end of the Bretton Woods system. Japan’s industrial production exhibits an upward
trend and decreasing growth. Daily changes in the New York Stock Exchange composite index seem to
fluctuate randomly around the zero line. The sample autocorrelations support this conjecture.
# compute sample autocorrelation for the NYSESW series
acf(na.omit(NYSESW), plot = F, lag.max = 10)
#>
#> Autocorrelations of series 'na.omit(NYSESW)', by lag
#>
#>
0
1
2
3
4
5
6
7
8
9
10
#>
1.000
0.040 -0.016 -0.023
0.000 -0.036 -0.027 -0.059
0.013
0.017
0.004
The first 10 sample autocorrelation coefficients are very close to zero. The default plot generated by
acf() provides further evidence.
# plot sample autocorrelation for the NYSESW series
acf(na.omit(NYSESW), main = "Sample Autocorrelation for NYSESW Data")

<!-- p.318 -->
CHAPTER 14. INTRODUCTION TO TIME SERIES REGRESSION AND FORECASTING
317
0
5
10
15
20
25
30
35
0.0
0.4
0.8
Lag
ACF
Sample Autocorrelation for NYSESW Data
The blue dashed bands represent values beyond which the autocorrelations are significantly different
from zero at 5% level. Even when the true autocorrelations are zero, we need to expect a few exceedences
— recall the definition of a type-I-error from Key Concept 3.5. For most lags we see that the sample
autocorrelation does not exceed the bands and there are only a few cases that lie marginally beyond
the limits.
Furthermore, the NYSESW series exhibits what econometricians call volatility clustering: there are periods
of high and periods of low variance. This is common for many financial time series.
14.3
Autoregressions
Autoregressive models are heavily used in economic forecasting. An autoregressive model relates a time
series variable to its past values. This section discusses the basic ideas of autoregressions models, shows
how they are estimated and discusses an application to forecasting GDP growth using R.
The First-Order Autoregressive Model
It is intuitive that the immediate past of a variable should have power to predict its near future. The
simplest autoregressive model uses only the most recent outcome of the time series observed to predict
future values. For a time series Yt such a model is called a first-order autoregressive model, often
abbreviated as AR(1), where the 1 indicates that the order of autoregression is one:
Yt = β0 + β1Yt−1 + ut
is the AR(1) population model of a time series Yt.
For the GDP growth series, an autoregressive model of order one uses only the information on GDP
growth observed in the last quarter to predict a future growth rate. The first-order autoregression
model of GDP growth can be estimated by computing OLS estimates in the regression of GDPGRt on
GDPGRt−1,
\
GDPGRt = ˆβ0 + ˆβ1GDPGRt−1.
(14.1)
Following the book we use data from 1962 to 2012 to estimate (14.1). This is easily done with the
function ar.ols() from the package stats.
