# Hypothesis Tests and Confidence Intervals in MR Models

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 144-144. Cite as [ITER/041_hypothesis_tests_and_confidence_intervals_in_mr.md p.N].

<!-- p.144 -->
Chapter 7
Hypothesis Tests and Confidence
Intervals in MR Models
This chapter discusses methods that allow to quantify the sampling uncertainty in the OLS estimator
of the coefficients in multiple regression models. The basis for this are hypothesis tests and confidence
intervals which, just as for the simple linear regression model, can be computed using basic R functions.
We will also tackle the issue of testing joint hypotheses on these coefficients.
Make sure the packages AER (Kleiber and Zeileis, 2008b) and stargazer (Hlavac, 2022) are installed
before you go ahead and replicate the examples. The safest way to do so is by checking whether the
following code chunk executes without any issues.
library(AER)
library(stargazer)
7.1
Hypothesis Tests and Confidence Intervals for a Single
Coefficient
We will first discuss how to compute standard errors, test hypotheses and construct confidence intervals
for a single regression coefficient βj in a multiple regression model. The basic idea is summarized in
Key Concept 7.1.
143
