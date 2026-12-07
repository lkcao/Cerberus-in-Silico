# Nonlinear Regression Functions > Nonlinear Effects on Test Scores of the Student-Teacher Ratio

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 191-198. Cite as [ITER/054_nonlinear_effects_on_test_scores_of_the_student.md p.N].

<!-- p.191 -->
CHAPTER 8. NONLINEAR REGRESSION FUNCTIONS
190
8.4
Nonlinear Effects on Test Scores of the Student-Teacher
Ratio
In this section we will discuss three specific questions about the relationship between test scores and
the student-teacher ratio:
1. Does the effect on test scores of decreasing the student-teacher ratio depend on the fraction of
English learners when we control for economic idiosyncrasies of the different districts?
2. Does this effect depend on the student-teacher ratio?
3. How strong is the effect of decreasing the student-teacher ratio (by two students per teacher) if
we take into account economic characteristics and nonlinearities?
To answer these questions we consider a total of seven models, some of which are nonlinear regression
specifications of the types that have been discussed before. As measures for the students’ economic
backgrounds, we additionally consider the regressors lunch and ln(income). We use the logarithm of
income because the analysis in Chapter 8.2 showed that the nonlinear relationship between income
and TestScores is approximately logarithmic. We do not include expenditure per pupil (expenditure)
because doing so would imply that expenditure varies with the student-teacher ratio (see Chapter 7.2
of the book for a detailed argument).
Nonlinear Regression Models of Test Scores
The considered model specifications are:
TestScorei =β0 + β1sizei + β4englishi + β9lunchi + ui.
(8.3)
(8.4)
TestScorei =β0 + β1sizei + β4englishi + β9lunchi + β10 ln(incomei) + ui.
(8.5)
(8.6)
TestScorei =β0 + β1sizei + β5HiELi + β6(HiELi × sizei) + ui.
(8.7)
(8.8)
TestScorei =β0 + β1sizei + β5HiELi + β6(HiELi × sizei) + β9lunchi + β10 ln(incomei) + ui. (8.9)
(8.10)
TestScorei =β0 + β1sizei + β2size2
i + β5HiELi + β9lunchi + β10 ln(incomei) + ui.
(8.11)
(8.12)
TestScorei =β0 + β1sizei + β2size2
i + β3size3
i + β5HiELi + β6(HiEL × size)
(8.13)
+ β7(HiELi × size2
i ) + β8(HiELi × size3
i ) + β9lunchi + β10 ln(incomei) + ui.
(8.14)
(8.15)
TestScorei =β0 + β1sizei + β2size2
i + β3size3
i + β4english + β9lunchi + β10 ln(incomei) + ui.
(8.16)
# estimate all models
TS_mod1 <- lm(score ~ size + english + lunch, data = CASchools)
TS_mod2 <- lm(score ~ size + english + lunch + log(income), data = CASchools)
TS_mod3 <- lm(score ~ size + HiEL + HiEL:size, data = CASchools)

<!-- p.192 -->
CHAPTER 8. NONLINEAR REGRESSION FUNCTIONS
191
TS_mod4 <- lm(score ~ size + HiEL + HiEL:size + lunch + log(income), data = CASchools)
TS_mod5 <- lm(score ~ size + I(sizeˆ2) + I(sizeˆ3) + HiEL + lunch + log(income),
data = CASchools)
TS_mod6 <- lm(score ~ size + I(sizeˆ2) + I(sizeˆ3) + HiEL + HiEL:size + HiEL:I(sizeˆ2) +
HiEL:I(sizeˆ3) + lunch + log(income), data = CASchools)
TS_mod7 <- lm(score ~ size + I(sizeˆ2) + I(sizeˆ3) + english + lunch + log(income),
data = CASchools)
We may use summary() to assess the models’ fit. Using stargazer() we may also obtain a tabular
representation of all regression outputs and which is more convenient for comparison of the models.
# gather robust standard errors in a list
rob_se <- list(sqrt(diag(vcovHC(TS_mod1, type = "HC1"))),
sqrt(diag(vcovHC(TS_mod2, type = "HC1"))),
sqrt(diag(vcovHC(TS_mod3, type = "HC1"))),
sqrt(diag(vcovHC(TS_mod4, type = "HC1"))),
sqrt(diag(vcovHC(TS_mod5, type = "HC1"))),
sqrt(diag(vcovHC(TS_mod6, type = "HC1"))),
sqrt(diag(vcovHC(TS_mod7, type = "HC1"))))
# generate a LaTeX table of regression outputs
stargazer(TS_mod1,
TS_mod2,
TS_mod3,
TS_mod4,
TS_mod5,
TS_mod6,
TS_mod7,
digits = 3,
dep.var.caption = "Dependent Variable: Test Score",
se = rob_se,
column.labels = c("(1)", "(2)", "(3)", "(4)", "(5)", "(6)", "(7)"))
Let us summarize what can be concluded from the results presented in Table 8.2.
First of all, the coefficient on size is statistically significant in all seven models. Adding ln(income) to
model (1) we find that the corresponding coefficient is statistically significant at 1% while all other
coefficients remain at their significance level. Furthermore, the estimate for the coefficient on size is
roughly 0.27 points larger, which may be a sign of attenuated omitted variable bias. We consider this a
reason to include ln(income) as a regressor in other models, too.
Regressions (3) and (4) aim to assess the effect of allowing for an interaction between size and HiEL,
without and with economic control variables. In both models, both the coefficient on the interaction
term and the coefficient on the dummy are not statistically significant. Thus, even with economic
controls we cannot reject the null hypotheses, that the effect of the student-teacher ratio on test scores
is the same for districts with high and districts with low share of English learning students.
Regression (5) includes a cubic term for the student-teacher ratio and omits the interaction between
size and HiEl. The results indicate that there is a nonlinear effect of the student-teacher ratio on test
scores (Can you verify this using an F-test of H0 : β2 = β3 = 0?)

<!-- p.193 -->
CHAPTER 8. NONLINEAR REGRESSION FUNCTIONS
192
Table 8.2:
Nonlinear Models of Test Scores
Dependent Variable: Test Score
score
(1)
(2)
(3)
(4)
(5)
(6)
(7)
size
−0.998∗∗∗
−0.734∗∗∗
−0.968
−0.531
64.339∗∗∗
83.702∗∗∗
65.285∗∗∗
(0.270)
(0.257)
(0.589)
(0.342)
(24.861)
(28.497)
(25.259)
english
−0.122∗∗∗
−0.176∗∗∗
−0.166∗∗∗
(0.033)
(0.034)
(0.034)
I(sizeˆ2)
−3.424∗∗∗
−4.381∗∗∗
−3.466∗∗∗
(1.250)
(1.441)
(1.271)
I(sizeˆ3)
0.059∗∗∗
0.075∗∗∗
0.060∗∗∗
(0.021)
(0.024)
(0.021)
lunch
−0.547∗∗∗
−0.398∗∗∗
−0.411∗∗∗
−0.420∗∗∗
−0.418∗∗∗
−0.402∗∗∗
(0.024)
(0.033)
(0.029)
(0.029)
(0.029)
(0.033)
log(income)
11.569∗∗∗
12.124∗∗∗
11.748∗∗∗
11.800∗∗∗
11.509∗∗∗
(1.819)
(1.798)
(1.771)
(1.778)
(1.806)
HiEL
5.639
5.498
−5.474∗∗∗
816.076∗∗
(19.515)
(9.795)
(1.034)
(327.674)
size:HiEL
−1.277
−0.578
−123.282∗∗
(0.967)
(0.496)
(50.213)
I(sizeˆ2):HiEL
6.121∗∗
(2.542)
I(sizeˆ3):HiEL
−0.101∗∗
(0.043)
Constant
700.150∗∗∗
658.552∗∗∗
682.246∗∗∗
653.666∗∗∗
252.050
122.353
244.809
(5.568)
(8.642)
(11.868)
(9.869)
(163.634)
(185.519)
(165.722)
Observations
420
420
420
420
420
420
420
R2
0.775
0.796
0.310
0.797
0.801
0.803
0.801
Adjusted R2
0.773
0.794
0.305
0.795
0.798
0.799
0.798
Note:
∗p<0.1; ∗∗p<0.05; ∗∗∗p<0.01

<!-- p.194 -->
CHAPTER 8. NONLINEAR REGRESSION FUNCTIONS
193
Consequently, regression (6) further explores whether the fraction of English learners impacts the
student-teacher ratio by using HiEL × size and the interactions HiEL × size2 and HiEL × size3. All
individual t-tests indicate that that there are significant effects. We check this using a robust F-test of
H0 : β6 = β7 = β8 = 0.
# check joint significance of the interaction terms
linearHypothesis(TS_mod6,
c("size:HiEL=0", "I(sizeˆ2):HiEL=0", "I(sizeˆ3):HiEL=0"),
vcov. = vcovHC, type = "HC1")
#> Linear hypothesis test
#>
#> Hypothesis:
#> size:HiEL = 0
#> I(sizeˆ2):HiEL = 0
#> I(sizeˆ3):HiEL = 0
#>
#> Model 1: restricted model
#> Model 2: score ~ size + I(sizeˆ2) + I(sizeˆ3) + HiEL + HiEL:size + HiEL:I(sizeˆ2) +
#>
HiEL:I(sizeˆ3) + lunch + log(income)
#>
#> Note: Coefficient covariance matrix supplied.
#>
#>
Res.Df Df
F
Pr(>F)
#> 1
413
#> 2
410
3 2.1885 0.08882 .
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
We find that the null can be rejected at the level of 5% and conclude that the regression function differs
for districts with high and low percentage of English learners.
Specification (7) uses a continuous measure for the share of English learners instead of a dummy
variable (and thus does not include interaction terms). We observe only small changes to the coefficient
estimates on the other regressors and thus conclude that the results observed for specification (5) are
not sensitive to the way the percentage of English learners is measured.
We continue by reproducing Figure 8.10 of the book for interpretation of the nonlinear specifications
(2), (5) and (7).
# scatterplot
plot(CASchools$size,
CASchools$score,
xlim = c(12, 28),
ylim = c(600, 740),
pch = 20,
col = "gray",
xlab = "Student-Teacher Ratio",
ylab = "Test Score")
# add a legend
legend("top",
legend = c("Linear Regression (2)",
"Cubic Regression (5)",
"Cubic Regression (7)"),

<!-- p.195 -->
CHAPTER 8. NONLINEAR REGRESSION FUNCTIONS
194
cex = 0.6,
ncol = 3,
lty = c(1, 1, 2),
col = c("blue", "red", "black"))
# data for use with predict()
new_data <- data.frame("size" = seq(16, 24, 0.05),
"english" = mean(CASchools$english),
"lunch" = mean(CASchools$lunch),
"income" = mean(CASchools$income),
"HiEL" = mean(CASchools$HiEL))
# add estimated regression function for model (2)
fitted <- predict(TS_mod2, newdata = new_data)
lines(new_data$size,
fitted,
lwd = 1.5,
col = "blue")
# add estimated regression function for model (5)
fitted <- predict(TS_mod5, newdata = new_data)
lines(new_data$size,
fitted,
lwd = 1.5,
col = "red")
# add estimated regression function for model (7)
fitted <- predict(TS_mod7, newdata = new_data)
lines(new_data$size,
fitted,
col = "black",
lwd = 1.5,
lty = 2)

<!-- p.196 -->
CHAPTER 8. NONLINEAR REGRESSION FUNCTIONS
195
15
20
25
600
640
680
720
Student−Teacher Ratio
Test Score
Linear Regression (2)
Cubic Regression (5)
Cubic Regression (7)
For the above figure all regressors except size are set to their sample averages. We see that the cubic
regressions (5) and (7) are almost identical. They indicate that the relation between test scores and
the student-teacher ratio only has a small amount of nonlinearity since they do not deviate much from
the regression function of (2).
The next code chunk reproduces Figure 8.11 of the book. We use plot() and points() to color
observations depending on HiEL. Again, the regression lines are drawn based on predictions using
average sample averages of all regressors except for size.
# draw scatterplot
# observations with HiEL = 0
plot(CASchools$size[CASchools$HiEL == 0],
CASchools$score[CASchools$HiEL == 0],
xlim = c(12, 28),
ylim = c(600, 730),
pch = 20,
col = "gray",
xlab = "Student-Teacher Ratio",
ylab = "Test Score")
# observations with HiEL = 1
points(CASchools$size[CASchools$HiEL == 1],
CASchools$score[CASchools$HiEL == 1],
col = "steelblue",
pch = 20)
# add a legend
legend("top",
legend = c("Regression (6) with HiEL=0", "Regression (6) with HiEL=1"),
cex = 0.7,
ncol = 2,
lty = c(1, 1),
col = c("green", "red"))
# data for use with 'predict()'
new_data <- data.frame("size" = seq(12, 28, 0.05),

<!-- p.197 -->
CHAPTER 8. NONLINEAR REGRESSION FUNCTIONS
196
"english" = mean(CASchools$english),
"lunch" = mean(CASchools$lunch),
"income" = mean(CASchools$income),
"HiEL" = 0)
# add estimated regression function for model (6) with HiEL=0
fitted <- predict(TS_mod6, newdata = new_data)
lines(new_data$size,
fitted,
lwd = 1.5,
col = "green")
# add estimated regression function for model (6) with HiEL=1
new_data$HiEL <- 1
fitted <- predict(TS_mod6, newdata = new_data)
lines(new_data$size,
fitted,
lwd = 1.5,
col = "red")
15
20
25
600
640
680
720
Student−Teacher Ratio
Test Score
Regression (6) with HiEL=0
Regression (6) with HiEL=1
The regression output shows that model (6) finds statistically significant coefficients on the interaction
terms HiEL : size, HiEL : size2 and HiEL : size3, i.e., there is evidence that the nonlinear
relationship connecting test scores and student-teacher ratio depends on the fraction of English learning
students in the district.
However, the above figure shows that this difference is not of practical
importance and is a good example for why one should be careful when interpreting nonlinear models:
although the two regression functions look different, we see that the slope of both functions is almost
identical for student-teacher ratios between 17 and 23. Since this range includes almost 90% of all
observations, we can be confident that nonlinear interactions between the fraction of English learners
and the student-teacher ratio can be neglected.
One might be tempted to object since both functions show opposing slopes for student-teacher ratios
below 15 and beyond 24. There are at least two possible objections:
1. There are only few observations with low and high values of the student-teacher ratio, so there is

<!-- p.198 -->
CHAPTER 8. NONLINEAR REGRESSION FUNCTIONS
197
only little information to be exploited when estimating the model. This means the estimated
function is less precise in the tails of the data set.
2. The above described behavior of the regression function, is a typical caveat when using cubic
functions since they generally show extreme behavior for extreme regressor values. Think of the
graph of f(x) = x3.
We thus find no clear evidence for a relation between class size and test scores on the percentage of
English learners in the district.
Summary
We are now able to answer the three questions posed at the beginning of this section.
1. In the linear models, the percentage of English learners has only little influence on the effect
on test scores from changing the student-teacher ratio. This result stays valid if we control for
economic background of the students. While the cubic specification (6) provides evidence that
the effect of the student-teacher ratio on test score depends on the share of English learners, the
strength of this effect is negligible.
2. When controlling for the students’ economic background we find evidence of nonlinearities in the
relationship between student-teacher ratio and test scores.
3. The linear specification (2) predicts that a reduction of the student-teacher ratio by two students
per teacher leads to an improvement in test scores of about −0.73 × (−2) = 1.46 points. Since the
model is linear, this effect is independent of the class size. Assume that the student-teacher ratio
is 20. For example, the nonlinear model (5) predicts that the reduction increases test scores by
64.33 · 18 + 182 · (−3.42) + 183 · (0.059) −(64.33 · 20 + 202 · (−3.42) + 203 · (0.059)) ≈3.3
points. If the ratio is 22, a reduction to 20 leads to a predicted improvement in test scores of
64.33 · 20 + 202 · (−3.42) + 203 · (0.059) −(64.33 · 22 + 222 · (−3.42) + 223 · (0.059)) ≈2.4
points. This suggests that the effect is stronger in smaller classes.
8.5
Exercises
This interactive part of the book is only available in the HTML version.
