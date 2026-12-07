# Hypothesis Tests and Confidence Intervals in SLR Model > Exercises

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 125-126. Cite as [ITER/033_exercises.md p.N].

<!-- p.125 -->
CHAPTER 5. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN SLR MODEL
124
−4
−2
0
2
4
0.0
0.2
0.4
β0
N = 10000   Bandwidth = 0.1488
Density
−4
−2
0
2
4
0.0
0.2
0.4
β1
N = 10000   Bandwidth = 0.1475
Density
The outcomes are consistent with our expectations: the empirical distributions of both the estimators
seem to track the theoretical t18 distribution quite closely.
5.7
Exercises
This interactive part of the book is only available in the HTML version.

<!-- p.126 -->
Chapter 6
Regression Models with Multiple
Regressors
In what follows we introduce linear regression models that use more than just one explanatory variable
and discuss important key concepts in multiple regression. As we broaden our scope beyond the
relationship of only two variables (the dependent variable and a single regressor) some potential new
issues arise such as multicollinearity and omitted variable bias (OVB). In particular, this chapter deals
with omitted variables and its implication for causal interpretation of OLS-estimated coefficients.
Naturally, we will discuss estimation of multiple regression models using R. We will also illustrate the
importance of thoughtful usage of multiple regression models via simulation studies that demonstrate
the consequences of using highly correlated regressors or misspecified models.
The packages AER (Kleiber and Zeileis, 2008b) and MASS (Ripley, 2023) are needed for reproducing the
code presented in this chapter. Make sure that the following code chunk executes without any errors.
library(AER)
library(MASS)
6.1
Omitted Variable Bias
The previous analysis of the relationship between test score and class size discussed in Chapters 4 and
5 has a major flaw: we ignored other determinants of the dependent variable (test score) that correlate
with the regressor (class size). Remember that influences on the dependent variable which are not
captured by the model are collected in the error term, which we so far assumed to be uncorrelated
with the regressor. However, this assumption is violated if we exclude determinants of the dependent
variable which vary with the regressor. This might induce an estimation bias, i.e., the mean of the OLS
estimator’s sampling distribution is no longer equals to the true mean. In our example we therefore
wrongly estimate the causal effect on test scores of a unit change in the student-teacher ratio, on
average. This issue is called omitted variable bias (OVB) and is summarized by Key Concept 6.1.
125
