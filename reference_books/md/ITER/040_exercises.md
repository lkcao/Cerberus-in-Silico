# Regression Models with Multiple Regressors > Exercises

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 143-144. Cite as [ITER/040_exercises.md p.N].

<!-- p.143 -->
CHAPTER 6. REGRESSION MODELS WITH MULTIPLE REGRESSORS
142
interactive 3D plot of the same density estimate used for plotting with persp(). Here you can see that
the shape of the distribution is somewhat stretched due to ρ = −0.20 and it is also apparent that both
estimators are unbiased since their joint density seems to be centered close to the true parameter vector
(β1, β2) = (2.5, 3).
This interactive part of the book is only available in the HTML version.
6.6
Exercises
This interactive part of the book is only available in the HTML version.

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
