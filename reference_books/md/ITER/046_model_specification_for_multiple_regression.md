# Hypothesis Tests and Confidence Intervals in MR Models > Model Specification for Multiple Regression

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 152-156. Cite as [ITER/046_model_specification_for_multiple_regression.md p.N].

<!-- p.152 -->
CHAPTER 7. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN MR MODELS
151
−1.5
−1.0
−0.5
0.0
0.5
0
2
4
6
8
95% Confidence Sets
Coefficients of STR
Coefficients of Expenditure
As the robust standard errors are slightly larger than those valid under homoskedasticity only in this
case, the robust confidence set is slightly larger. This is analogous to the confidence intervals for the
individual coefficients.
7.5
Model Specification for Multiple Regression
Choosing a regression specification, i.e., selecting the variables to be included in a regression model, is
a difficult task. However, there are some guidelines on how to proceed. The goal is clear: obtaining an
unbiased and precise estimate of the causal effect of interest. As a starting point, think about omitted
variables, that is, to avoid possible bias by using suitable control variables. Omitted variables bias in
the context of multiple regression is explained in Key Concept 7.3. A second step could be to compare
different specifications by measures of fit. However, as we shall see one should not rely solely on ¯R2.
Key Concept 7.3
Omitted Variable Bias in Multiple Regression
Omitted variable bias is the bias in the OLS estimator that arises when regressors correlate
with an omitted variable. For omitted variable bias to arise, two things must be true:
1. At least one of the included regressors must be correlated with the omitted variable.
2. The omitted variable must be a determinant of the dependent variable, Y .
We will now discuss an example where we may encounter potential omitted variable bias in a multiple
regression model:
Consider again the estimated regression equation
\
TestScore = 686.0
(8.7) −1.10
(0.43) × STR −0.650
(0.031) × english.
We are interested in estimating the causal effect of class size on test score. There might be a bias
due to omitting “outside learning opportunities” from our regression since such a measure could be

<!-- p.153 -->
CHAPTER 7. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN MR MODELS
152
a determinant of the students’ test scores and could also be correlated with both regressors already
included in the model (so that both conditions of Key Concept 7.3 are fulfilled). “Outside learning
opportunities” are a complicated concept that is difficult to quantify. A surrogate we can consider instead
is the students’ economic background which are strongly related to outside learning opportunities: think
of wealthy parents that are able to provide time and/or money for private tuition of their children. We
thus augment the model with the variable lunch, the percentage of students that qualify for a free or
subsidized lunch in school due to family incomes below a certain threshold, and reestimate the model.
# estimate the model and print the summary to console
model <- lm(score ~ STR + english + lunch, data = CASchools)
coeftest(model, vcov. = vcovHC, type = "HC1")
#>
#> t test of coefficients:
#>
#>
Estimate Std. Error
t value
Pr(>|t|)
#> (Intercept) 700.149957
5.568453 125.7351 < 2.2e-16 ***
#> STR
-0.998309
0.270080
-3.6963 0.0002480 ***
#> english
-0.121573
0.032832
-3.7029 0.0002418 ***
#> lunch
-0.547345
0.024107 -22.7046 < 2.2e-16 ***
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
Thus, the estimated regression line is
\
TestScore = 700.15
(5.56) −1.00
(0.27) × STR −0.12
(0.03) × english −0.55
(0.02) × lunch.
We observe no substantial changes in the conclusion about the effect of STR on TestScore: the
coefficient on STR changes by only 0.1 and retains its significance.
Although the difference in estimated coefficients is not big in this case, it is useful to keep lunch to
make the assumption of conditional mean independence more credible (see Chapter 7.5 of the book).
Model Specification in Theory and in Practice
Key Concept 7.4 lists some common pitfalls when using R2 and ¯R2 to evaluate the predictive ability of
regression models.

<!-- p.154 -->
CHAPTER 7. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN MR MODELS
153
Key Concept 7.4
R2 and ¯R2: What They Tell You — and What They Do not
The R2 and ¯R2 tell you whether the regressors are good at explaining the variation of the
independent variable in the sample. If the R2 (or ¯R2) is nearly 1, then the regressors produce a
good prediction of the dependent variable in that sample, in the sense that the variance of
OLS residuals is small compared to the variance of the dependent variable. If the R2 (or ¯R2) is
nearly 0, the opposite is true.
The R2 and ¯R2 do not tell you whether:
1. An included variable is statistically significant.
2. The regressors are the true cause of the movements in the dependent variable.
3. There is omitted variable bias.
4. You have chosen the most appropriate set of regressors.
For example, think of regressing TestScore on PLS which measures the available parking lot space in
thousand square feet. You are likely to observe a significant coefficient of reasonable magnitude and
moderate to high values for R2 and ¯R2. The reason for this is that parking lot space is correlated with
many determinants of the test score like location, class size, financial endowment and so on. Although
we do not have observations on PLS, we can use R to generate some relatively realistic data.
# set seed for reproducibility
set.seed(1)
# generate observations for parking lot space
CASchools$PLS <- c(22 * CASchools$income
- 15 * CASchools$STR
+ 0.2 * CASchools$expenditure
+ rnorm(nrow(CASchools), sd = 80) + 3000)
# plot parking lot space against test score
plot(CASchools$PLS,
CASchools$score,
xlab = "Parking Lot Space",
ylab = "Test Score",
pch = 20,
col = "steelblue")

<!-- p.155 -->
CHAPTER 7. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN MR MODELS
154
4000
4500
5000
620
660
700
Parking Lot Space
Test Score
# regress test score on PLS
summary(lm(score ~ PLS, data = CASchools))
#>
#> Call:
#> lm(formula = score ~ PLS, data = CASchools)
#>
#> Residuals:
#>
Min
1Q
Median
3Q
Max
#> -42.608 -11.049
0.342
12.558
37.105
#>
#> Coefficients:
#>
Estimate Std. Error t value Pr(>|t|)
#> (Intercept) 4.897e+02
1.227e+01
39.90
<2e-16 ***
#> PLS
4.002e-02
2.981e-03
13.43
<2e-16 ***
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
#>
#> Residual standard error: 15.95 on 418 degrees of freedom
#> Multiple R-squared:
0.3013, Adjusted R-squared:
0.2996
#> F-statistic: 180.2 on 1 and 418 DF,
p-value: < 2.2e-16
PLS is generated as a linear function of expenditure, income, STR and a random disturbance.
Therefore the data suggest that there is some positive relationship between parking lot space and test
score. In fact, when estimating the model
TestScore = β0 + β1 × PLS + u.
(7.1)
using lm() we find that the coefficient on PLS is positive and significantly different from zero. Also
R2 and ¯R2 are about 0.3 which is a lot more than the roughly 0.05 observed when regressing the test
scores on the class sizes only. This suggests that increasing the parking lot space boosts a school’s test
scores and that model (7.1) does even better in explaining heterogeneity in the dependent variable than
a model with STR as the only regressor. Keeping in mind how PLS is constructed this comes as no
surprise. It is evident that the high R2 cannot be used to conclude that the estimated relation between
parking lot space and test scores is causal: the (relatively) high R2 is due to correlation between PLS
and other determinants and/or control variables. Increasing parking lot space is not an appropriate
measure to generate more learning success!

<!-- p.156 -->
CHAPTER 7. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN MR MODELS
155
7.6
Analysis of the Test Score Data Set
Chapter 6 and some of the previous sections have stressed that it is important to include control
variables in regression models if it is plausible that there are omitted factors. In our example of test
scores, we want to estimate the causal effect of a change in the student-teacher ratio on test scores. We
now provide an example of how to use multiple regression in order to alleviate omitted variable bias
and demonstrate how to report this results using R.
So far we have considered two variables that control for unobservable student characteristics which
correlate with the student-teacher ratio and are assumed to have an impact on test scores:
• English, the percentage of English learning students.
• lunch, the share of students that qualify for a subsidized or even a free lunch at school.
Another new variable provided with CASchools is calworks, the percentage of students that qualify
for the CalWorks income assistance program. Students eligible for CalWorks live in families with a
total income below the threshold for the subsidized lunch program so both variables are indicators for
the share of economically disadvantaged children. Both indicators are highly correlated.
# estimate the correlation between 'calworks' and 'lunch'
cor(CASchools$calworks, CASchools$lunch)
#> [1] 0.7394218
There is no unambiguous way to proceed when deciding which variable to use. In any case it may not
be a good idea to use both variables as regressors in view of collinearity. Therefore, we also consider
alternative model specifications.
For a start, we plot student characteristics against test scores.
# set up arrangement of plots
m <- rbind(c(1, 2), c(3, 0))
graphics::layout(mat = m)
# scatterplots
plot(score ~ english,
data = CASchools,
col = "steelblue",
pch = 20,
xlim = c(0, 100),
cex.main = 0.7,
xlab="English",
ylab="Score",
main = "Percentage of English language learners")
plot(score ~ lunch,
data = CASchools,
col = "steelblue",
pch = 20,
cex.main = 0.7,
xlab="Lunch",
ylab="Score",
main = "Percentage qualifying for reduced price lunch")
plot(score ~ calworks,
data = CASchools,
