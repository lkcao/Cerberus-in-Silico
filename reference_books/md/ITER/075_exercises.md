# Regression with a Binary Dependent Variable > Exercises

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 267-268. Cite as [ITER/075_exercises.md p.N].

<!-- p.267 -->
CHAPTER 11. REGRESSION WITH A BINARY DEPENDENT VARIABLE
266
#>
insurance + selfemp + single + hschool + unemp
#>
#> Note: Coefficient covariance matrix supplied.
#>
#>
Res.Df Df
F Pr(>F)
#> 1
2366
#> 2
2364
2 0.2473 0.7809
Since p-value ≈0.77 for this test, the null cannot be rejected. Nonetheless, we can reject the hypothesis
that there is no racial discrimination at all since the corresponding F-test has a p-value of about 0.002.
linearHypothesis(probit_HMDA4,
test = "F",
c("blackyes=0", "blackyes:pirat=0", "blackyes:hirat=0"),
vcov = vcovHC, type = "HC1")
#> Linear hypothesis test
#>
#> Hypothesis:
#> blackyes = 0
#> blackyes:pirat = 0
#> blackyes:hirat = 0
#>
#> Model 1: restricted model
#> Model 2: deny ~ black * (pirat + hirat) + lvrat + chist + mhist + phist +
#>
insurance + selfemp + single + hschool + unemp
#>
#> Note: Coefficient covariance matrix supplied.
#>
#>
Res.Df Df
F
Pr(>F)
#> 1
2367
#> 2
2364
3 4.7774 0.002534 **
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
Summary
Models (1) to (6) provide evidence that there is an effect of being African American on the probability
of a mortgage application denial: in all specifications, the effect is estimated to be positive (ranging from
4% to 5%) and is significantly different from zero at the 1% level. While the linear probability model
seems to slightly overestimate this effect, it still can be used as an approximation to an intrinsically
nonlinear relationship.
See Chapters 11.4 and 11.5 of the book for a discussion of external and internal validity of this study
and some concluding remarks on regression models where the dependent variable is binary.
11.5
Exercises
This interactive part of the book is only available in the HTML version.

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
