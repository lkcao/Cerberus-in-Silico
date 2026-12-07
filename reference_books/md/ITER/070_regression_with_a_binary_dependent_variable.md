# Regression with a Binary Dependent Variable

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 247-248. Cite as [ITER/070_regression_with_a_binary_dependent_variable.md p.N].

<!-- p.247 -->
Chapter 11
Regression with a Binary Dependent
Variable
This chapter, we discuss a special class of regression models that aim to explain a limited dependent
variable. In particular, we consider models where the dependent variable is binary. We will see that in
such models, the regression function can be interpreted as a conditional probability function of the
binary dependent variable.
We review the following concepts:
• the linear probability model,
• the Probit model,
• the Logit model,
• maximum likelihood estimation of nonlinear regression models.
Of course, we will also see how to estimate above models using R and discuss an application where we
examine the question whether there is racial discrimination in the U.S. mortgage market.
The following packages and their dependencies are needed for reproduction of the code chunks presented
throughout this chapter on your computer:
• AER (Kleiber and Zeileis, 2008b),
• stargazer (Hlavac, 2022).
Check whether the following code chunk runs without any errors.
library(AER)
library(stargazer)
246

<!-- p.248 -->
CHAPTER 11. REGRESSION WITH A BINARY DEPENDENT VARIABLE
247
11.1
Binary Dependent Variables and the Linear Probability
Model
Key Concept 11.1
The Linear Probability Model
The linear regression model
Yi = β0 + β1 + X1i + β2X2i + · · · + βkXki + ui
with a binary dependent variable Yi is called the linear probability model.
In the linear
probability model we have
E(Y |X1, X2, . . . , Xk) = P(Y = 1|X1, X2, . . . , X3)
where
P(Y = 1|X1, X2, . . . , Xk) = β0 + β1 + X1 + β2X2 + · · · + βkXk.
Thus, βj can be interpreted as the change in the probability that Yi = 1, holding constant
the other k −1 regressors. Just as in common multiple regression, the βj can be estimated
using OLS and the robust standard error formulas can be used for hypothesis testing and
computation of confidence intervals.
In most linear probability models, R2 has no meaningful interpretation since the regression
line can never fit the data perfectly if the dependent variable is binary and the regressors are
continuous. This can be seen in the application below.
It is essential to use robust standard errors since the ui in a linear probability model are always
heteroskedastic.
Linear probability models are easily estimated in R using the function lm().
Mortgage Data
Following the book, we start by loading the data set HMDA which provides data that relate to mortgage
applications filed in Boston in the year of 1990.
# load `AER` package and attach the HMDA data
library(AER)
data(HMDA)
We continue by inspecting the first few observations and compute summary statistics afterwards.
# inspect the data
head(HMDA)
#>
deny pirat hirat
lvrat chist mhist phist unemp selfemp insurance condomin
#> 1
no 0.221 0.221 0.8000000
5
2
no
3.9
no
no
no
#> 2
no 0.265 0.265 0.9218750
2
2
no
3.2
no
no
no
#> 3
no 0.372 0.248 0.9203980
1
2
no
3.2
no
no
no
#> 4
no 0.320 0.250 0.8604651
1
2
no
4.3
no
no
no
#> 5
no 0.360 0.350 0.6000000
1
1
no
3.2
no
no
no
#> 6
no 0.240 0.170 0.5105263
1
1
no
3.9
no
no
no
#>
afam single hschool
#> 1
no
no
yes
