# Nonlinear Regression Functions > A General Strategy for Modelling Nonlinear Regression Functions

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 161-164. Cite as [ITER/050_a_general_strategy_for_modelling_nonlinear_regre.md p.N].

<!-- p.161 -->
Chapter 8
Nonlinear Regression Functions
Until now we assumed the regression function to be linear, i.e., we have treated the slope parameter of
the regression function as a constant. This implies that the effect on Y of a one unit change in X does
not depend on the level of X. If, however, the effect of a change in X on Y does depend on the value
of X, we should use a nonlinear regression function.
Just like for the previous chapter, the packages AER (Kleiber and Zeileis, 2008b) and stargazer (Hlavac,
2022) are required for reproduction of the code presented in this chapter. Check whether the code
chunk below executes without any error messages.
library(AER)
library(stargazer)
8.1
A General Strategy for Modelling Nonlinear Regression
Functions
Let us have a look at an example where using a nonlinear regression function is better suited for
estimating the population relationship between the regressor, X, and the regressand, Y : the relationship
between the income of schooling districts and their test scores.
# prepare the data
library(AER)
data(CASchools)
CASchools$size <- CASchools$students/CASchools$teachers
CASchools$score <- (CASchools$read + CASchools$math) / 2
We start our analysis by computing the correlation between both variables.
cor(CASchools$income, CASchools$score)
#> [1] 0.7124308
Here, income and test scores are positively related: school districts with above average income tend to
achieve above average test scores. Does a linear regression function model the data adequately? Let us
plot the data and add a linear regression line.
# fit a simple linear model
linear_model<- lm(score ~ income, data = CASchools)
160

<!-- p.162 -->
CHAPTER 8. NONLINEAR REGRESSION FUNCTIONS
161
# plot the observations
plot(CASchools$income, CASchools$score,
col = "steelblue",
pch = 20,
xlab = "District Income (thousands of dollars)",
ylab = "Test Score",
cex.main = 0.9,
main = "Test Score vs. District Income and a Linear OLS Regression Function")
# add the regression line to the plot
abline(linear_model,
col = "red",
lwd = 2)
legend("bottomright", legend="linear fit",lwd=2,col="red")
10
20
30
40
50
620
660
700
Test Score vs. District Income and a Linear OLS Regression Function
District Income (thousands of dollars)
Test Score
linear fit
As pointed out in the book, the linear regression line seems to overestimate the true relationship when
income is very high or very low and underestimates it for the middle income group.
Fortunately, OLS does not only handle linear functions of the regressors. We can, for example, model
test scores as a function of income and the square of income. The corresponding regression model is
TestScorei = β0 + β1 × incomei + β2 × income2
i + ui,
called a quadratic regression model. That is, income2 is treated as an additional explanatory variable.
Hence, the quadratic model is a special case of a multivariate regression model. When fitting the model
with lm() we have to use the ^ operator in conjunction with the function I() to add the quadratic term
as an additional regressor to the argument formula. This is because the regression formula we pass to
formula is converted to an object of the class formula. For objects of this class, the operators +, -, *
and ^ have a nonarithmetic interpretation. I() ensures that they are used as arithmetical operators,
see ?I,
# fit the quadratic Model
quadratic_model <- lm(score ~ income + I(incomeˆ2), data = CASchools)
# obtain the model summary

<!-- p.163 -->
CHAPTER 8. NONLINEAR REGRESSION FUNCTIONS
162
coeftest(quadratic_model, vcov. = vcovHC, type = "HC1")
#>
#> t test of coefficients:
#>
#>
Estimate
Std. Error
t value
Pr(>|t|)
#> (Intercept) 607.3017435
2.9017544 209.2878 < 2.2e-16 ***
#> income
3.8509939
0.2680942
14.3643 < 2.2e-16 ***
#> I(incomeˆ2)
-0.0423084
0.0047803
-8.8505 < 2.2e-16 ***
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
The output tells us that the estimated regression function is
\
TestScorei = 607.3
(2.90) + 3.85
(0.27) × incomei −0.0423
(0.0048) × income2
i .
This model allows us to test the hypothesis that the relationship between test scores and district income
is linear against the alternative that it is quadratic. This corresponds to testing
H0 : β2 = 0 vs. H1 : β2̸ = 0,
since β2 = 0 corresponds to a simple linear equation and β2̸ = 0 implies a quadratic relationship. We
find that t = (ˆβ2 −0)/SE(ˆβ2) = −0.0423/0.0048 = −8.81 so the null is rejected at any common level of
significance and we conclude that the relationship is nonlinear. This is consistent with the impression
gained from the plot.
We now draw the same scatter plot as for the linear model and add the regression line for the quadratic
model. Because abline() can only draw straight lines, it cannot be used here. lines() is a function
which allows to draw nonstraight lines, see ?lines. The most basic call of lines() is lines(x_values,
y_values) where x_values and y_values are vectors of the same length that provide coordinates
of the points to be sequentially connected by a line. This makes it necessary to sort the coordinate
pairs according to the X-values. Here we use the function order() to sort the fitted values of score
according to the observations of income.
# draw a scatterplot of the observations for income and test score
plot(CASchools$income, CASchools$score,
col
= "steelblue",
pch = 20,
xlab = "District Income (thousands of dollars)",
ylab = "Test Score",
main = "Estimated Linear and Quadratic Regression Functions")
# add a linear function to the plot
abline(linear_model, col = "green", lwd = 2)
# add quatratic function to the plot
order_id <- order(CASchools$income)
lines(x = CASchools$income[order_id],
y = fitted(quadratic_model)[order_id],
col = "red",
lwd = 2)

<!-- p.164 -->
CHAPTER 8. NONLINEAR REGRESSION FUNCTIONS
163
legend("bottomright",legend=c("Linear Line","Quadratic Line"),
lwd=2,col=c("green","red"))
10
20
30
40
50
620
660
700
Estimated Linear and Quadratic Regression Functions
District Income (thousands of dollars)
Test Score
Linear Line
Quadratic Line
We see that the quadratic function does fit the data much better than the linear function.
8.2
Nonlinear Functions of a Single Independent Variable
Polynomials
The approach used to obtain a quadratic model can be generalized to polynomial models of arbitrary
degree r,
Yi = β0 + β1Xi + β2X2
i + · · · + βrXr
i + ui.
A cubic model for instance can be estimated in the same way as the quadratic model; we just have to
use a polynomial of degree r = 3 in income. This is conveniently done using the function poly().
# estimate a cubic model
cubic_model <- lm(score ~ poly(income, degree = 3, raw = TRUE), data = CASchools)
poly() generates orthogonal polynomials which are orthogonal to the constant by default. Here, we
set raw = TRUE such that raw polynomials are evaluated, see ?poly.
In practice the question will arise which polynomial order should be chosen. First, similarly as for
r = 2, we can test the null hypothesis that the true relation is linear against the alternative hypothesis
that the relationship is a polynomial of degree r:
H0 : β2 = 0, β3 = 0, . . . , βr = 0
vs.
H1 : at least one βj̸ = 0, j = 2, . . . , r.
This is a joint null hypothesis with r −1 restrictions so it can be tested using the F-test presented in
Chapter 7. linearHypothesis() can be used to conduct such tests. For example, we may test the
null of a linear model against the alternative of a polynomial of a maximal degree r = 3 as follows.
# test the hypothesis of a linear model against quadratic or polynomial
# alternatives
