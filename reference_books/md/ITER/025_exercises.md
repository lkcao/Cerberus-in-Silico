# Linear Regression with One Regressor > Exercises

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 99-100. Cite as [ITER/025_exercises.md p.N].

<!-- p.99 -->
CHAPTER 4. LINEAR REGRESSION WITH ONE REGRESSOR
98
2
4
6
8
10
2
4
6
8
X
Y
Set1
Set2
Evidently, the green regression line does far better in describing data sampled from the bivariate normal
distribution stated in (4.3) than the red line. This is a nice example for demonstrating why we are
interested in a high variance of the regressor X: more variance in the Xi means more information from
which the precision of the estimation benefits.
4.6
Exercises
This interactive part of the book is only available in the HTML version.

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
