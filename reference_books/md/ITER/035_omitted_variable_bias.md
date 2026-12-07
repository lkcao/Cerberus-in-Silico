# Regression Models with Multiple Regressors > Omitted Variable Bias

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 126-129. Cite as [ITER/035_omitted_variable_bias.md p.N].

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

<!-- p.127 -->
CHAPTER 6. REGRESSION MODELS WITH MULTIPLE REGRESSORS
126
Key Concept 6.1
Omitted Variable Bias in Regression with a Single Regressor
Omitted variable bias is the bias in the OLS estimator that arises when the regressor, X, is
correlated with an omitted variable. For omitted variable bias to occur, two conditions must be
fulfilled:
1. X is correlated with the omitted variable.
2. The omitted variable is a determinant of the dependent variable Y .
Together, 1. and 2. result in a violation of the first OLS assumption E(ui|Xi) = 0. Formally,
the resulting bias can be expressed as
ˆβ1
p−→β1 + ρXu
σu
σX
.
(6.1)
See Appendix 6.1 of the book for a detailed derivation. (6.1) states that OVB is a problem
that cannot be solved by increasing the number of observations used to estimate β1, as ˆβ1 is
inconsistent: OVB prevents the estimator from converging in probability to the true parameter
value. Strength and direction of the bias are determined by ρXu, the correlation between the
error term and the regressor.
In the example of test score and class size, it is easy to come up with variables that may cause such a
bias, if omitted from the model. As mentioned in the book, a highly relevant variable could be the
percentage of English learners in the school district: it is plausible that the ability to speak, read and
write English is an important factor for successful learning. Therefore, students that are still learning
English are likely to perform worse in tests than native speakers. Also, it is conceivable that the share
of English learning students is bigger in school districts where class sizes are relatively large: think of
poor urban districts where a lot of immigrants live.
Let us think about a possible bias induced by omitting the share of English learning students (PctEL)
in view of (6.1). When the estimated regression model does not include PctEL as a regressor although
the true data generating process (DGP) is
TestScore = β0 + β1 × STR + β2 × PctEL
(6.2)
where STR and PctEL are correlated, we have
ρST R,P ctEL̸ = 0.
Let us investigate this using R. After defining our variables we may compute the correlation between
STR and PctEL as well as the correlation between STR and TestScore.
# load the AER package
library(AER)
# load the data set
data(CASchools)
# define variables
CASchools$STR <- CASchools$students/CASchools$teachers

<!-- p.128 -->
CHAPTER 6. REGRESSION MODELS WITH MULTIPLE REGRESSORS
127
CASchools$score <- (CASchools$read + CASchools$math)/2
# compute correlations
cor(CASchools$STR, CASchools$score)
#> [1] -0.2263627
cor(CASchools$STR, CASchools$english)
#> [1] 0.1876424
The fact that bρST R,T estscore = −0.2264 is cause for concern that Omitting PctEL leads to a negatively
biased estimate ˆβ1 which is bρST R,T estscore = −0.2264 since this indicates that ρXu < 0. As a consequence
we expect ˆβ1, the coefficient on STR, to be too large in absolute value. Put differently, the OLS
estimate of ˆβ1 suggests that small classes improve test scores, but that the effect of small classes is
overestimated as it captures the effect of having fewer English learners, too.
What happens to the magnitude of ˆβ1 if we add the variable PctEL to the regression, that is, if we
estimate the model
TestScore = β0 + β1 × STR + β2 × PctEL + u
instead? And what do we expect about the sign of ˆβ2, the estimated coefficient on PctEL? Following
the reasoning above we should still end up with a negative but larger coefficient estimate ˆβ1 than before
and a negative estimate ˆβ2.
Let us estimate both regression models and compare.
Performing a multiple regression in R is
straightforward. One can simply add additional variables to the right hand side of the formula
argument of the function lm() by using their names and the + operator.
# estimate both regression models
mod <- lm(score ~ STR, data = CASchools)
mult.mod <- lm(score ~ STR + english, data = CASchools)
# print the results to the console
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
mult.mod
#>
#> Call:
#> lm(formula = score ~ STR + english, data = CASchools)
#>
#> Coefficients:
#> (Intercept)
STR
english
#>
686.0322
-1.1013
-0.6498
We find the outcomes to be consistent with our expectations.
The following section discusses some theory on multiple regression models.

<!-- p.129 -->
CHAPTER 6. REGRESSION MODELS WITH MULTIPLE REGRESSORS
128
6.2
The Multiple Regression Model
The multiple regression model extends the basic concept of the simple regression model discussed in
chapters 4 and 5. A multiple regression model enables us to estimate the effect on Yi of changing
a regressor X1i if the remaining regressors X2i, X3i . . . , Xki do not vary. In fact we already have
performed estimation of the multiple regression model (6.2) using R in the previous section. The
interpretation of the coefficient on student-teacher ratio is the effect on test scores of a one unit change
student-teacher ratio if the percentage of English learners is kept constant.
Just like in the simple regression model, we assume the true relationship between Y
and
X1i, X2i . . . . . . , Xki to be linear. On average, this relation is given by the population regression function
E(Yi|X1i = x1, X2i = x2, X3i = x3, . . . , Xki = xk) = β0 + β1x1 + β2x2 + β3x3 + · · · + βkxk.
(6.3)
As in the simple regression model, the relation
Yi = β0 + β1X1i + β2X2i + β3X3i + · · · + βkXki
does not hold exactly since there are disturbing influences to the dependent variable Y we cannot
observe as explanatory variables. Therefore we add an error term u which represents deviations of the
observations from the population regression line to (6.3). This yields the population multiple regression
model
Yi = β0 + β1X1i + β2X2i + β3X3i + · · · + βkXki + ui, i = 1, . . . , n.
(6.4)
Key Concept 6.2 summarizes the core concepts of the multiple regression model.
Key Concept 6.2
The Multiple Regression Model
• Yi is the ith observation in the dependent variable. Observations on the k regressors are
denoted by X1i, X2i, . . . , Xki and ui is the error term.
• The average relationship between Y and the regressors is given by the population regression
line
E(Yi|X1i = x1, X2i = x2, X3i = x3, . . . , Xki = xk) = β0 +β1x1 +β2x2 +β3x3 +· · ·+βkxk.
• β0 is the intercept; it is the expected value of Y when all Xs equal 0. βj , j = 1, . . . , k are
the coefficients on Xj , j = 1, . . . , k. β1 measures the expected change in Yi that results
from a one unit change in X1i while holding all other regressors constant.
How can we estimate the coefficients of the multiple regression model (6.4)? We will not go too much
into detail on this issue as our focus is on using R. However, it should be pointed out that, similarly to
the simple regression model, the coefficients of the multiple regression model can be estimated using
OLS. As in the simple model, we seek to minimize the sum of squared mistakes by choosing estimates
b0, b1, . . . , bk for the coefficients β0, β1, . . . , βk such that
n
X
i=1
(Yi −b0 −b1X1i −b2X2i −· · · −bkXki)2
(6.5)
is minimized. Note that (6.5) is simply an extension of SSR in the case with just one regressor and a
constant. The estimators that minimize (6.5) are hence denoted by ˆβ0, ˆβ1, . . . , ˆβk and, as in the simple
