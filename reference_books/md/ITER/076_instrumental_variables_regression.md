# Instrumental Variables Regression

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 268-268. Cite as [ITER/076_instrumental_variables_regression.md p.N].

<!-- p.268 -->
Chapter 12
Instrumental Variables Regression
As discussed in Chapter 9, regression models may suffer from problems like omitted variables, measure-
ment errors and simultaneous causality. If so, the error term is correlated with the regressor of interest
and so that the corresponding coefficient is estimated inconsistently. So far we have assumed that we
can add the omitted variables to the regression to mitigate the risk of biased estimation of the causal
effect of interest. However, if omitted factors cannot be measured or are not available for other reasons,
multiple regression cannot solve the problem. The same issue arises if there is simultaneous causality.
When causality runs from X to Y and vice versa, there will be an estimation bias that cannot be
corrected for by multiple regression.
A general technique for obtaining a consistent estimator of the coefficient of interest is instrumental
variables (IV) regression. In this chapter we focus on the IV regression tool called two-stage least
squares (TSLS). The first sections briefly recap the general mechanics and assumptions of IV regression
and show how to perform TSLS estimation using R. Next, IV regression is used for estimating the
elasticity of the demand for cigarettes — a classical example where multiple regression fails to do the
job because of simultaneous causality.
Just like for the previous chapter, the packages AER (Kleiber and Zeileis, 2008b) and stargazer (Hlavac,
2022) are required for reproducing the code presented in this chapter. Check whether the code chunk
below executes without any error messages.
library(AER)
library(stargazer)
12.1
The IV Estimator with a Single Regressor and a Single
Instrument
Consider the simple regression model
Yi = β0 + β1Xi + ui ,
i = 1, . . . , n
(12.1)
where the error term ui is correlated with the regressor Xi (X is endogenous) such that OLS is
inconsistent for the true β1. In the most simple case, IV regression uses a single instrumental variable
Z to obtain a consistent estimator for β1.
Z must satisfy two conditions to be a valid instrument:
267
