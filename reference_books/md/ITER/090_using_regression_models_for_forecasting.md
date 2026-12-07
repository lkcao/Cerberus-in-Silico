# Introduction to Time Series Regression and Forecasting > Using Regression Models for Forecasting

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 311-311. Cite as [ITER/090_using_regression_models_for_forecasting.md p.N].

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
