# Experiments and Quasi-Experiments > Exercises

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 309-310. Cite as [ITER/088_exercises.md p.N].

<!-- p.309 -->
CHAPTER 13. EXPERIMENTS AND QUASI-EXPERIMENTS
308
Summary
This chapter has introduced the concept of causal effects in randomized controlled experiments and
quasi-experiments where variations in circumstances or accidents of nature are treated as sources of
“as if” random assignment to treatment. We have also discussed methods that allow for consistent
estimation of these effects in both settings. These included the differences estimator, the differences-
in-differences estimator as well as sharp and fuzzy regression discontinuity design estimators. It was
shown how to apply these estimation techniques in R.
In an empirical application we have shown how to replicate the results of the analysis of the STAR data
presented in Chapter 13.3 of the book using R. This study uses a randomized controlled experiment to
assess whether smaller classes improve students’ performance on standardized tests. Being related to a
randomized controlled experiment, the data of this study is fundamentally different to those used in the
cross-section studies in Chapters 4 to 8. We therefore have motivated usage of a differences estimator.
Chapter 12.4 demonstrated how estimates of treatment effects can be obtained when the design of the
study is a quasi-experiment that allows for differences-in-differences or regression discontinuity design
estimators. In particular, we have introduced functions of the package rddtools that are convenient
for estimation as well as graphical analysis when estimating a regression discontinuity design.
13.5
Exercises
The subsequent exercises guide you in reproducing some of the results presented in one of the most
famous DID studies by Card and Krueger (1994). The authors use geography as the “as if” random
treatment assignment to study the effect on employment in fast food restaurants caused by an increase
in the state minimum wage in New Jersey in the year of 1992, see Chapter 13.4.
The study is based on survey data collected in February 1992 and in November 1992, after New Jersey’s
minimum wage rose by $0.80 from $4.25 to $5.05 in April 1992.
Estimating the effect of the wage increase simply by computing the change in employment in New
Jersey (as you are asked to do in Exercise 3) would fail to control for omitted variables. By using
Pennsylvania as a control in a difference-in-differences (DID) model one can control for variables with a
common influence on New Jersey (treatment group) and Pennsylvania (control group). This reduces
the risk of omitted variable bias enormously and even works when these variables are unobserved.
For the DID approach to work we must assume that New Jersey and Pennsylvania have parallel trends
over time, i.e., we assume that the (unobserved) factors influence employment in Pennsylvania and New
Jersey in the same manner. This allows to interpret an observed change in employment in Pennsylvania
as the change New Jersey would have experienced if there was no increase in minimum wage (and vice
versa).
Against to what standard economic theory would suggest, the authors did not find evidence that the
increased minimum wage induced an increase in unemployment in New Jersey using the DID approach:
quite the contrary, their results suggest that the $0.80 minimum wage increase in New Jersey led to a
2.75 full-time equivalent (FTE) increase in employment.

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
