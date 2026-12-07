# Hypothesis Tests and Confidence Intervals in SLR Model

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 100-100. Cite as [ITER/026_hypothesis_tests_and_confidence_intervals_in_slr.md p.N].

<!-- p.100 -->
Chapter 5
Hypothesis Tests and Confidence
Intervals in SLR Model
This chapter continues our treatment of the simple linear regression model. The following subsections
discuss how we may use our knowledge about the sampling distribution of the OLS estimator in order
to make statements regarding its uncertainty.
These subsections cover the following topics:
• Testing Hypotheses regarding regression coefficients.
• Confidence intervals for regression coefficients.
• Regression when X is a dummy variable.
• Heteroskedasticity and Homoskedasticity.
The packages AER (Kleiber and Zeileis, 2008b) and scales (Wickham and Seidel, 2022) are required
for reproduction of the code chunks presented throughout this chapter. The package scales provides
additional generic plot scaling methods. Make sure both packages are installed before you proceed.
The safest way to do so is by checking whether the following code chunk executes without any errors.
library(AER)
library(scales)
5.1
Testing Two-Sided Hypotheses concerning the Slope Coef-
ficient
Using the fact that ˆβ1 is approximately normally distributed in large samples (see Key Concept 4.4),
testing hypotheses about the true value β1 can be done as in Chapter 3.2.
Key Concept 5.1
General Form of the t-Statistic
Remember from Chapter 3 that a general t-statistic has the form
t = estimated value −hypothesized value
standard error of the estimator
.
99
