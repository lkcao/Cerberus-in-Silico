# Introduction to Time Series Regression and Forecasting

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 310-311. Cite as [ITER/089_introduction_to_time_series_regression_and_forec.md p.N].

<!-- p.310 -->
Chapter 14
Introduction to Time Series
Regression and Forecasting
Time series data is collected for a single entity over time. This is fundamentally different from cross-
section data which is data on multiple entities at the same point in time. Time series data allows
estimation of the effect on Y of a change in X over time. This is what econometricians call a dynamic
causal effect. Let us go back to the application of cigarette consumption of Chapter 12 where we were
interested in estimating the effect on cigarette demand of a price increase caused by a raise of the
general sales tax. One might use time series data to assess the causal effect of a tax increase on smoking
both, initially and in subsequent periods.
Another application of time series data is forecasting. For example, weather services use time series
data to predict tomorrow’s temperature by, inter alia, using today’s temperature and temperatures of
the past. To motivate an economic example, central banks are interested in forecasting next month’s
unemployment rates.
The remaining chapters in the book deal with econometric techniques for analyzing time series data,
as well as their applications in forecasting and estimating dynamic causal effects. This section covers
the basic concepts presented in Chapter 14 of the book, explains how to visualize time series data and
demonstrates how to estimate simple autoregressive models, where the regressors are past values of the
dependent variable or other variables. In this context we also discuss the concept of stationarity, an
important property which has far-reaching consequences.
Most empirical applications in this chapter are concerned with forecasting and use data on U.S.
macroeconomic indicators or financial time series like Gross Domestic Product (GDP), the unemployment
rate or excess stock returns.
The following packages and their dependencies are needed for reproduction of the code chunks presented
throughout this chapter:
• AER (Kleiber and Zeileis, 2008b),
• dynlm (Zeileis, 2019),
• forecast (Hyndman et al., 2023),
• readxl (Wickham and Bryan, 2023),
• stargazer (Hlavac, 2022),
• scales (Wickham and Seidel, 2022),
• quantmod (Ryan and Ulrich, 2023),
• urca (Pfaff, 2008).
309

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
