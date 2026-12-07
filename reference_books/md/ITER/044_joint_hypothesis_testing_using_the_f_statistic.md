# Hypothesis Tests and Confidence Intervals in MR Models > Joint Hypothesis Testing using the F-Statistic

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 148-150. Cite as [ITER/044_joint_hypothesis_testing_using_the_f_statistic.md p.N].

<!-- p.148 -->
CHAPTER 7. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN MR MODELS
147
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
The estimated effect of a one unit change in the student-teacher ratio on test scores with expenditure
and the share of english learning pupils held constant is −0.29, which is rather small. What is more,
the coefficient on STR is not significantly different from zero anymore even at 10% since p-value = 0.55.
Can you come up with an interpretation for these findings (see Chapter 7.1 of the book)?
The
insignificance of ˆβ1 could be due to a larger standard error of ˆβ1 resulting from adding expenditure to
the model so that we estimate the coefficient on size less precisely. This illustrates the issue of strongly
correlated regressors (imperfect multicollinearity). The correlation between STR and expenditure can
be computed using cor().
# compute the sample correlation between 'STR' and 'expenditure'
cor(CASchools$STR, CASchools$expenditure)
#> [1] -0.6199822
Altogether, we conclude that the new model provides no evidence that changing the student-teacher
ratio, e.g., by hiring new teachers, has any effect on the test scores while keeping expenditures per
student and the share of English learners constant.
7.3
Joint Hypothesis Testing using the F-Statistic
The estimated model is
\
TestScore = 649.58
(15.21) −0.29
(0.48) × STR −0.66
(0.04) × english + 3.87
(1.41) × expenditure.
Now, can we reject the hypothesis that the coefficient on size and the coefficient on expenditure
are zero? To answer this, we have to resort to joint hypothesis tests. A joint hypothesis imposes
restrictions on multiple regression coefficients. This is different from conducting individual t-tests where
a restriction is imposed on a single coefficient. Chapter 7.2 of the book explains why testing hypotheses
about the model coefficients one at a time is different from testing them jointly.
The homoskedasticity-only F-Statistic is given by
F = (SSRrestricted −SSRunrestricted)/q
SSRunrestricted/(n −k −1)
with SSRrestricted being the sum of squared residuals from the restricted regression, i.e., the regression
where we impose the restriction. SSRunrestricted is the sum of squared residuals from the full model,
q is the number of restrictions under the null and k is the number of regressors in the unrestricted
regression.
It is fairly easy to conduct F-tests in R. We can use the function linearHypothesis()contained in the
package car.
# estimate the multiple regression model
model <- lm(score ~ STR + english + expenditure, data = CASchools)
# execute the function on the model object and provide both linear restrictions
# to be tested as strings
linearHypothesis(model, c("STR=0", "expenditure=0"))
#> Linear hypothesis test

<!-- p.149 -->
CHAPTER 7. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN MR MODELS
148
#>
#> Hypothesis:
#> STR = 0
#> expenditure = 0
#>
#> Model 1: restricted model
#> Model 2: score ~ STR + english + expenditure
#>
#>
Res.Df
RSS Df Sum of Sq
F
Pr(>F)
#> 1
418 89000
#> 2
416 85700
2
3300.3 8.0101 0.000386 ***
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
The output reveals that the F-statistic for this joint hypothesis test is about 8.01 and the corresponding
p-value is 0.0004. Thus, we can reject the null hypothesis that both coefficients are zero at any level of
significance commonly used in practice.
A heteroskedasticity-robust version of this F-test (which leads to the same conclusion) can be conducted
as follows:
# heteroskedasticity-robust F-test
linearHypothesis(model, c("STR=0", "expenditure=0"), white.adjust = "hc1")
#> Linear hypothesis test
#>
#> Hypothesis:
#> STR = 0
#> expenditure = 0
#>
#> Model 1: restricted model
#> Model 2: score ~ STR + english + expenditure
#>
#> Note: Coefficient covariance matrix supplied.
#>
#>
Res.Df Df
F
Pr(>F)
#> 1
418
#> 2
416
2 5.4337 0.004682 **
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
The standard output of a model summary also reports an F-statistic and the corresponding p-value.
The null hypothesis belonging to this F-test is that all of the population coefficients in the model
except for the intercept are zero, so the hypotheses are
H0 : β1 = 0, β2 = 0, β3 = 0
vs.
H1 : βj̸ = 0 for at least one j = 1, 2, 3.
This is also called the overall regression F-statistic and the null hypothesis is obviously different from
testing if only β1 and β3 are zero.
We now check whether the F-statistic belonging to the p-value listed in the model’s summary coincides
with the result reported by linearHypothesis().
# execute the function on the model object and provide the restrictions
# to be tested as a character vector

<!-- p.150 -->
CHAPTER 7. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN MR MODELS
149
linearHypothesis(model, c("STR=0", "english=0", "expenditure=0"))
#> Linear hypothesis test
#>
#> Hypothesis:
#> STR = 0
#> english = 0
#> expenditure = 0
#>
#> Model 1: restricted model
#> Model 2: score ~ STR + english + expenditure
#>
#>
Res.Df
RSS Df Sum of Sq
F
Pr(>F)
#> 1
419 152110
#> 2
416
85700
3
66410 107.45 < 2.2e-16 ***
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
# Access the overall F-statistic from the model's summary
summary(model)$fstatistic
#>
value
numdf
dendf
#> 107.4547
3.0000 416.0000
The entry value is the overall F-statistics and it equals the result of linearHypothesis(). The F-test
rejects the null hypothesis that the model has no power in explaining test scores. It is important to
know that the F-statistic reported by summary is not robust to heteroskedasticity.
7.4
Confidence Sets for Multiple Coefficients
Based on the F-statistic that we have previously encountered, we can specify confidence sets. Confidence
sets are analogous to confidence intervals for single coefficients. As such, confidence sets consist of
combinations of coefficients that contain the true combination of coefficients in, say, 95% of all cases if
we could repeatedly draw random samples, just like in the univariate case. Put differently, a confidence
set is the set of all coefficient combinations for which we cannot reject the corresponding joint null
hypothesis tested using an F-test.
The confidence set for two coefficients is an ellipse which is centered around the point defined by both
coefficient estimates. Again, there is a very convenient way to plot the confidence set for two coefficients
of model objects, namely the function confidenceEllipse() from the car package.
We now plot the 95% confidence ellipse for the coefficients on STR and expenditure from the regression
conducted above. By specifying the additional argument fill, the confidence set is colored.
# draw the 95% confidence set for coefficients on STR and expenditure
confidenceEllipse(model,
fill = T,
lwd = 0,
which.coef = c("STR", "expenditure"),
main = "95% Confidence Set",
ylab="Coefficients of Expenditure",
xlab="Coefficients of STR")
