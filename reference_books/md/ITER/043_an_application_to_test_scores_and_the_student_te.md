# Hypothesis Tests and Confidence Intervals in MR Models > An Application to Test Scores and the Student-Teacher Ratio

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 146-148. Cite as [ITER/043_an_application_to_test_scores_and_the_student_te.md p.N].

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

<!-- p.147 -->
CHAPTER 7. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN MR MODELS
146
"upper" = coef(model) + qnorm(0.95) * rob_se)
#>
(Intercept)
STR
english
#> lower
671.6756 -1.8132659 -0.7008195
#> upper
700.3889 -0.3893254 -0.5987341
Knowing how to use R to make inference about the coefficients in multiple regression models, you can
now answer the following question:
Can the null hypothesis that a change in the student-teacher ratio, STR, has no significant influence
on test scores, scores, — if we control for the percentage of students learning English in the district,
english, — be rejected at the 10% and the 5% level of significance?
The output above shows that zero is not an element of the confidence interval for the coefficient on STR
such that we can reject the null hypothesis at significance levels of 5% and 10%. The same conclusion
can be made via the p-value for STR: 0.00398 < 0.05 = α.
Note that rejection at the 5%-level implies rejection at the 10% level (why?).
Recall from Chapter 5.2 the 95% confidence interval computed above does not tell us that a one-unit
decrease in the student-teacher ratio has an effect on test scores that lies in the interval with a lower
bound of −1.9497 and an upper bound of −0.2529. Once a confidence interval has been computed, a
probabilistic statement like this is wrong: either the interval contains the true parameter or it does not.
We do not know which is true.
Another Augmentation of the Model
What is the average effect on test scores of reducing the student-teacher ratio when the expenditures
per pupil and the percentage of english learning pupils are held constant?
Let us augment our model by an additional regressor that is a measure for expenditure per pupil. Using
?CASchools we find that CASchools contains the variable expenditure, which provides expenditure
per student.
Our model now is
TestScore = β0 + β1 × STR + β2 × english + β3 × expenditure + u
with expenditure being the total amount of expenditure per pupil in the district (thousands of dollars).
Let us now estimate the model:
# scale expenditure to thousands of dollars
CASchools$expenditure <- CASchools$expenditure/1000
# estimate the model
model <- lm(score ~ STR + english + expenditure, data = CASchools)
coeftest(model, vcov. = vcovHC, type = "HC1")
#>
#> t test of coefficients:
#>
#>
Estimate Std. Error
t value Pr(>|t|)
#> (Intercept) 649.577947
15.458344
42.0212
< 2e-16 ***
#> STR
-0.286399
0.482073
-0.5941
0.55277
#> english
-0.656023
0.031784 -20.6398
< 2e-16 ***
#> expenditure
3.867901
1.580722
2.4469
0.01482 *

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
