# Hypothesis Tests and Confidence Intervals in MR Models > Hypothesis Tests and Confidence Intervals for a Single Coefficient

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 144-146. Cite as [ITER/042_hypothesis_tests_and_confidence_intervals_for_a.md p.N].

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

<!-- p.145 -->
CHAPTER 7. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN MR MODELS
144
Key Concept 7.1
Testing the Hypothesis βj = βj,0 Against the Alternative βj̸ = βj,0
1. Compute the standard error of ˆβj.
2. Compute the t-statistic,
tact =
ˆβj −βj,0
SE( ˆβj)
.
3. Compute the p-value,
p-value = 2Φ(−|tact|)
where tact is the value of the t-statistic actually computed. Reject the hypothesis at the
5% significance level if the p-value is less than 0.05 or, equivalently, if |tact| > 1.96.
The standard error and (typically) the t-statistic and the corresponding p-value for testing
βj = 0 are computed automatically by suitable R functions, e.g., by summary().
Testing a single hypothesis about the significance of a coefficient in the multiple regression model
proceeds similarly to the process in the simple regression model.
You can easily see this by inspecting the coefficient summary of the regression model
TestScore = β0 + β1 × STRβ2 × english + u
already discussed in Chapter 6. Let us review this:
model <- lm(score ~ STR + english, data = CASchools)
coeftest(model, vcov. = vcovHC, type = "HC1")
#>
#> t test of coefficients:
#>
#>
Estimate Std. Error
t value Pr(>|t|)
#> (Intercept) 686.032245
8.728225
78.5993
< 2e-16 ***
#> STR
-1.101296
0.432847
-2.5443
0.01131 *
#> english
-0.649777
0.031032 -20.9391
< 2e-16 ***
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
You can verify that these quantities are computed as in the simple regression model by manually
calculating the t-statistics or p-values using the provided output above and using R as a calculator.
For example, using the definition of the p-value for a two-sided test as given in Key Concept 7.1, we
can confirm the p-value for a test of the hypothesis that the coefficient β1, the coefficient on size, to
be approximately zero.
# compute two-sided p-value
2 * (1 - pt(abs(coeftest(model, vcov. = vcovHC, type = "HC1")[2, 3]),
df = model$df.residual))
#> [1] 0.01130921

<!-- p.146 -->
CHAPTER 7. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN MR MODELS
145
Key Concept 7.2
Confidence Intervals for a Single Coefficient in Multiple Regression
A 95% two-sided confidence interval for the coefficient βj is an interval that contains the true
value of βj with a 95% probability; that is, it contains the true value of βj in 95% of repeated
samples. Equivalently, it is the set of values of βj that cannot be rejected by a 5% two-sided
hypothesis test. When the sample size is large, the 95% confidence interval for βj is
h
ˆβj −1.96 × SE(ˆβj), ˆβj + 1.96 × SE( ˆβj)
i
.
7.2
An Application to Test Scores and the Student-Teacher
Ratio
Let us take a look at the regression from Section 6.3 again.
Computing confidence intervals for individual coefficients in the multiple regression model proceeds as
in the simple regression model using the function confint().
model <- lm(score ~ STR + english, data = CASchools)
confint(model)
#>
2.5 %
97.5 %
#> (Intercept) 671.4640580 700.6004311
#> STR
-1.8487969
-0.3537944
#> english
-0.7271113
-0.5724424
To obtain confidence intervals at another level, say 90%, just set the argument level in our call of
confint() accordingly.
confint(model, level = 0.9)
#>
5 %
95 %
#> (Intercept) 673.8145793 698.2499098
#> STR
-1.7281904
-0.4744009
#> english
-0.7146336
-0.5849200
The output now reports the desired 90% confidence intervals for all coefficients.
One drawback of using confint() is that it doesn’t utilize robust standard errors for calculating the
confidence interval. To create large-sample confidence intervals that account for robust standard errors,
you can easily do manually using the following approach.
# compute robust standard errors
rob_se <- diag(vcovHC(model, type = "HC1"))ˆ0.5
# compute robust 95% confidence intervals
rbind("lower" = coef(model) - qnorm(0.975) * rob_se,
"upper" = coef(model) + qnorm(0.975) * rob_se)
#>
(Intercept)
STR
english
#> lower
668.9252 -1.9496606 -0.7105980
#> upper
703.1393 -0.2529307 -0.5889557
# compute robust 90% confidence intervals
rbind("lower" = coef(model) - qnorm(0.95) * rob_se,
