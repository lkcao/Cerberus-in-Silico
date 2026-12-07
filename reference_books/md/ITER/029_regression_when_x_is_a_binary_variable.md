# Hypothesis Tests and Confidence Intervals in SLR Model > Regression when X is a Binary Variable

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 109-112. Cite as [ITER/029_regression_when_x_is_a_binary_variable.md p.N].

<!-- p.109 -->
CHAPTER 5. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN SLR MODEL
108
# compute 95% confidence interval for coefficients in 'linear_model' by hand
lm_sum <- summary(linear_model)
c("lower" = lm_sum$coef[2,1] - qt(0.975, df = lm_sum$df[2]) * lm_sum$coef[2, 2],
"upper" = lm_sum$coef[2,1] + qt(0.975, df = lm_sum$df[2]) * lm_sum$coef[2, 2])
#>
lower
upper
#> -3.222980 -1.336636
The upper and the lower bounds coincide. We have used the 0.975-quantile of the t418 distribution
to get the exact result reported by confint. Obviously, this interval does not contain the value zero
which, as we have already seen in the previous section, leads to the rejection of the null hypothesis
β1,0 = 0.
5.3
Regression when X is a Binary Variable
Instead of using a continuous regressor X, we might be interested in running the regression
Yi = β0 + β1Di + ui,
(5.2)
where Di is a binary variable, a so-called dummy variable. For example, we may define Di as follows:
Di =
(
1 if STR in ith school district < 20
0 if STR in ith school district ≥20.
(5.3)
The regression model now is
TestScorei = β0 + β1Di + ui.
(5.4)
Let us see how these data look like in a scatter plot:
# Create the dummy variable as defined above
CASchools$D <- CASchools$STR < 20
# Compute the average score when D=1 (low
STR)
mean.score.for.D.1 <- mean(CASchools$score[CASchools$D == TRUE])
# Compute the average score when D=0 (high STR)
mean.score.for.D.0 <- mean(CASchools$score[CASchools$D == FALSE])
plot( CASchools$score ~ CASchools$D,
# provide the data to be plotted
pch = 19,
# use filled circles as plot symbols
cex = 0.5,
# set size of plot symbols to 0.5
col = "Steelblue",
# set the symbols' color to "Steelblue"
xlab = expression(D[i]),
# Set title and axis names
ylab = "Test Score",
main = "Dummy Regression")
# Add the average for each group

<!-- p.110 -->
CHAPTER 5. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN SLR MODEL
109
points( y = mean.score.for.D.0, x = 0,
col="red", pch = 19)
points( y = mean.score.for.D.1, x = 1,
col="red", pch = 19)
0.0
0.2
0.4
0.6
0.8
1.0
620
660
700
Dummy Regression
Di
Test Score
With D as the regressor, it is not useful to think of β1 as a slope parameter since Di ∈{0, 1}, i.e., we
only observe two discrete values instead of a continuum of regressor values. There is no continuous line
depicting the conditional expectation function E(TestScorei|Di) since this function is solely defined
for x-positions 0 and 1.
Therefore, the interpretation of the coefficients in this regression model is as follows:
• E(Yi|Di = 0) = β0, so β0 is the expected test score in districts where Di = 0 and STR is above
20.
• E(Yi|Di = 1) = β0 + β1 or, using the result above, β1 = E(Yi|Di = 1) −E(Yi|Di = 0). Thus, β1
is the difference in group-specific expectations, i.e., the difference in expected test score between
districts with STR < 20 and those with STR ≥20.
We will now use R to estimate the dummy regression model as defined by the equations (5.2) and (5.3) .
# estimate the dummy regression model
dummy_model <- lm(score ~ D, data = CASchools)
summary(dummy_model)
#>
#> Call:
#> lm(formula = score ~ D, data = CASchools)
#>
#> Residuals:
#>
Min
1Q
Median
3Q
Max
#> -50.496 -14.029
-0.346
12.884
49.504
#>
#> Coefficients:
#>
Estimate Std. Error t value Pr(>|t|)
#> (Intercept)
650.077
1.393 466.666
< 2e-16 ***
#> DTRUE
7.169
1.847
3.882
0.00012 ***
#> ---

<!-- p.111 -->
CHAPTER 5. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN SLR MODEL
110
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
#>
#> Residual standard error: 18.74 on 418 degrees of freedom
#> Multiple R-squared:
0.0348, Adjusted R-squared:
0.0325
#> F-statistic: 15.07 on 1 and 418 DF,
p-value: 0.0001202
summary() function indicates that the p-value for testing whether the coefficient on (Intercept)
is zero is reported to be < 2e-16. This scientific notation implies that the p-value is extremely
tiny, smaller than
2
1016 . This small value is a result of the limitation of computers to handle
extremely minute numbers. In fact,
2
1016 is the smallest possble number R can work with.
The vector CASchools$D has the type logical (to see this, use typeof(CASchools$D)) which is shown
in the output of summary(dummy_model): the label DTRUE states that all entries TRUE are coded as 1
and all entries FALSE are coded as 0. Thus, the interpretation of the coefficient DTRUE is same as stated
above for β1.
One can see that the expected test score in districts with STR < 20 (Di = 1) is predicted to be
650.1 + 7.17 = 657.27 while districts with STR ≥20 (Di = 0) are expected to have an average test
score of only 650.1.
Group specific predictions can be added to the plot by execution of the following code chunk.
# add group specific predictions to the plot
points(x = CASchools$D,
y = predict(dummy_model),
col = "red",
pch = 20)
Here we use the function predict() to obtain estimates of the group specific means. The red dots
represent these sample group averages. Accordingly, ˆβ1 = 7.17 can be seen as the difference in group
averages.
summary(dummy_model) also answers the question whether there is a statistically significant difference
in group means. This in turn would support the hypothesis that students perform differently when
they are taught in small classes. We can assess this by a two-tailed test of the hypothesis H0 : β1 = 0.
Conveniently, the t-statistic and the corresponding p-value for this test are computed by summary().
Since t value = 3.88 > 1.96, we reject the null hypothesis at the 5% level of significance. The same
conclusion results when using the p-value, which reports significance up to the 0.00012% level.
As done with linear_model, we may alternatively use the function confint() to compute a 95%
confidence interval for the true difference in means and see if the hypothesized value is an element of
this confidence set.
# confidence intervals for coefficients in the dummy regression model
confint(dummy_model)
#>
2.5 %
97.5 %
#> (Intercept) 647.338594 652.81500
#> DTRUE
3.539562
10.79931
We reject the hypothesis that there is no difference between group means at the 5% significance level
since β1,0 = 0 lies outside of [3.54, 10.8], the 95% confidence interval for the coefficient on D.

<!-- p.112 -->
CHAPTER 5. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN SLR MODEL
111
5.4
Heteroskedasticity and Homoskedasticity
All inference made in the previous chapters relies on the assumption that the error variance does not
vary as regressor values change. But this will often not be the case in empirical applications.
Key Concept 5.4
Heteroskedasticity and Homoskedasticity
• The error term of our regression model is homoskedastic if the variance of the conditional
distribution of ui given Xi, V ar(ui|Xi = x), is constant for all observations in our sample:
Var(ui|Xi = x) = σ2 ∀i = 1, . . . , n.
• If instead there is dependence of the conditional variance of ui on Xi, the error term is
said to be heteroskedastic. We then write
Var(ui|Xi = x) = σ2
i ∀i = 1, . . . , n.
• Homoskedasticity is a special case of heteroskedasticity.
For a better understanding of heteroskedasticity, we generate some bivariate heteroskedastic data,
estimate a linear regression model and then use box plots to depict the conditional distributions of the
residuals.
# load scales package for adjusting color opacities
library(scales)
# generate some heteroskedastic data:
# set seed for reproducibility
set.seed(123)
# set up vector of x coordinates
x <- rep(c(10, 15, 20, 25), each = 25)
# initialize vector of errors
e <- c()
# sample 100 errors such that the variance increases with x
e[1:25] <- rnorm(25, sd = 10)
e[26:50] <- rnorm(25, sd = 15)
e[51:75] <- rnorm(25, sd = 20)
e[76:100] <- rnorm(25, sd = 25)
# set up y
y <- 720 - 3.3 * x + e
# Estimate the model
mod <- lm(y ~ x)
# Plot the data
plot(x = x,
