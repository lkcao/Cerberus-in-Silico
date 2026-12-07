# Hypothesis Tests and Confidence Intervals in SLR Model > Testing Two-Sided Hypotheses concerning the Slope Coefficient

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 100-104. Cite as [ITER/027_testing_two_sided_hypotheses_concerning_the_slop.md p.N].

<!-- p.100 -->
Chapter 5
Hypothesis Tests and Confidence
Intervals in SLR Model
This chapter continues our treatment of the simple linear regression model. The following subsections
discuss how we may use our knowledge about the sampling distribution of the OLS estimator in order
to make statements regarding its uncertainty.
These subsections cover the following topics:
• Testing Hypotheses regarding regression coefficients.
• Confidence intervals for regression coefficients.
• Regression when X is a dummy variable.
• Heteroskedasticity and Homoskedasticity.
The packages AER (Kleiber and Zeileis, 2008b) and scales (Wickham and Seidel, 2022) are required
for reproduction of the code chunks presented throughout this chapter. The package scales provides
additional generic plot scaling methods. Make sure both packages are installed before you proceed.
The safest way to do so is by checking whether the following code chunk executes without any errors.
library(AER)
library(scales)
5.1
Testing Two-Sided Hypotheses concerning the Slope Coef-
ficient
Using the fact that ˆβ1 is approximately normally distributed in large samples (see Key Concept 4.4),
testing hypotheses about the true value β1 can be done as in Chapter 3.2.
Key Concept 5.1
General Form of the t-Statistic
Remember from Chapter 3 that a general t-statistic has the form
t = estimated value −hypothesized value
standard error of the estimator
.
99

<!-- p.101 -->
CHAPTER 5. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN SLR MODEL
100
Key Concept 5.2
Testing Hypotheses regarding β1
For testing the hypothesis H0 : β1 = β1,0, we need to perform the following steps:
1. Compute the standard error of ˆβ1, SE(ˆβ1)
SE(ˆβ1) =
q
ˆσ2
ˆβ1,
ˆσ2
ˆβ1 = 1
n ×
1
n−2
Pn
i=1(Xi −X)2 ˆui
2
 1
n
Pn
i=1(Xi −X)22 .
2. Compute the t-statistic
t =
ˆβ1 −β1,0
SE(ˆβ1)
.
3. Given a two sided alternative (H1 : β1̸ = β1,0) we reject at the 5% level if |tact| > 1.96 or,
equivalently, if the p-value is less than 0.05.
Recall the definition of the p-value:
p-value = PrH0
"
ˆβ1 −β1,0
SE(ˆβ1)
 >

ˆβact
1
−β1,0
SE(ˆβ1)

#
= PrH0(|t| > |tact|)
= 2 · Φ(−|tact|).
The last transformation is due to the normal approximation for large samples.
Consider again the OLS regression stored in linear_model from Chapter 4 that gave us the regression
line
\
TestScore = 698.9
(9.47) −2.28
(0.49) × STR , R2 = 0.051 , SER = 18.6.
Copy and execute the following code chunk if the above model object is not available in your working
environment.
# load the `CASchools` dataset
data(CASchools)
# add student-teacher ratio
CASchools$STR <- CASchools$students/CASchools$teachers
# add average test-score
CASchools$score <- (CASchools$read + CASchools$math)/2
# estimate the model
linear_model <- lm(score ~ STR, data = CASchools)
For testing a hypothesis concerning the slope parameter (the coefficient on STR), we need SE(ˆβ1), the
standard error of the respective point estimator. As is common in the literature, standard errors are
presented in parentheses below the point estimates.
Key Concept 5.1 reveals that it is rather cumbersome to compute the standard error and thereby the
t-statistic by hand. The question you should be asking yourself right now is: can we obtain these

<!-- p.102 -->
CHAPTER 5. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN SLR MODEL
101
values with minimum effort using R? Yes, we can. Let us first use summary() to get a summary on the
estimated coefficients in linear_model.
Note: Throughout the textbook, robust standard errors are reported. We consider it instructive to
keep things simple at the beginning and thus start out with simple examples that do not allow for robust
inference. Standard errors that are robust to heteroskedasticity are introduced in Chapter 5.4 where we
also demonstrate how they can be computed using R. A discussion of heteroskedasticity-autocorrelation
robust standard errors takes place in Chapter 15.
# print the summary of the coefficients to the console
summary(linear_model)$coefficients
#>
Estimate Std. Error
t value
Pr(>|t|)
#> (Intercept) 698.932949
9.4674911 73.824516 6.569846e-242
#> STR
-2.279808
0.4798255 -4.751327
2.783308e-06
The second column of the coefficients’ summary reports SE(ˆβ0) and SE(ˆβ1). Also, in the third
column t value, we find t-statistics tact suitable for tests of the separate hypotheses H0 : β0 = 0 and
H0 : β1 = 0. Furthermore, the output provides us with p-values corresponding to both tests against the
two-sided alternatives H1 : β0̸ = 0 respectively, H1 : β1̸ = 0 in the fourth column of the table.
Let us have a closer look at the test of
H0 : β1 = 0
vs.
H1 : β1̸ = 0.
We have
tact = −2.279808 −0
0.4798255
≈−4.75.
What does this tell us about the significance of the estimated coefficient? We reject the null hypothesis
at the 5% level of significance since |tact| > 1.96. That is, the observed test statistic falls into the
rejection region as p-value = 2.78·10−6 < 0.05. We conclude that the coefficient is significantly different
from zero. In other words, we reject the hypothesis that the class size has no influence on the students
test scores at the 5% level.
Note that although the difference is negligible in the present case as we will see later, summary()
does not perform the normal approximation but calculates p-values using the t-distribution instead.
Generally, the degrees of freedom of the assumed t-distribution are determined in the following manner:
DF = n −k −1,
where n is the number of observations used to estimate the model and k is the number of regressors,
excluding the intercept. In our case, we have n = 420 observations and the only regressor is STR so
k = 1. The simplest way to determine the model degrees of freedom is:
# determine residual degrees of freedom
linear_model$df.residual
#> [1] 418
Hence, for the assumed sampling distribution of ˆβ1 we have
ˆβ1 ∼t418
such that the p-value for a two-sided significance test can be obtained by executing the following code:

<!-- p.103 -->
CHAPTER 5. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN SLR MODEL
102
2 * pt(-4.751327, df = 418)
#> [1] 2.78331e-06
The result is very close to the value provided by summary(). However since n is sufficiently large one
could just as well use the standard normal density to compute the p-value:
2 * pnorm(-4.751327)
#> [1] 2.02086e-06
The difference is indeed negligible. These findings tell us that, if H0 : β1 = 0 is true and we were to
repeat the whole process of gathering observations and estimating the model, observing a ˆβ1 ≥| −2.28|
is very unlikely!
Using R we may visualize how such a statement is made when using the normal approximation. This
reflects the principles depicted in figure 5.1 in the book. Do not let the following code chunk deter
you: the code is somewhat longer than the usual examples and looks unappealing but there is a lot
of repetition since color shadings and annotations are added on both tails of the normal distribution.
We recommend to execute the code step by step in order to see how the graph is augmented with the
annotations.
# Plot the standard normal on the support [-6,6]
t <- seq(-6, 6, 0.01)
plot(x = t,
y = dnorm(t, 0, 1),
type = "l",
col = "steelblue",
lwd = 2,
yaxs = "i",
axes = F,
ylab = "",
main = expression("Calculating the p-value of a Two-sided Test when"
~ tˆact ~ "=-4.75"),
cex.lab = 0.7,
cex.main = 1)
tact <- -4.75
axis(1, at = c(0, -1.96, 1.96, -tact, tact), cex.axis = 0.7)
# Shade the critical regions using polygon():
# critical region in left tail
polygon(x = c(-6, seq(-6, -1.96, 0.01), -1.96),
y = c(0, dnorm(seq(-6, -1.96, 0.01)), 0),
col = 'orange')
# critical region in right tail
polygon(x = c(1.96, seq(1.96, 6, 0.01), 6),
y = c(0, dnorm(seq(1.96, 6, 0.01)), 0),
col = 'orange')

<!-- p.104 -->
CHAPTER 5. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN SLR MODEL
103
# Add arrows and texts indicating critical regions and the p-value
arrows(-3.5, 0.2, -2.5, 0.02, length = 0.1)
arrows(3.5, 0.2, 2.5, 0.02, length = 0.1)
arrows(-5, 0.16, -4.75, 0, length = 0.1)
arrows(5, 0.16, 4.75, 0, length = 0.1)
text(-3.5, 0.22,
labels = expression("0.025"~"="~over(alpha, 2)),
cex = 0.7)
text(3.5, 0.22,
labels = expression("0.025"~"="~over(alpha, 2)),
cex = 0.7)
text(-5, 0.18,
labels = expression(paste("-|",t[act],"|")),
cex = 0.7)
text(5, 0.18,
labels = expression(paste("|",t[act],"|")),
cex = 0.7)
# Add ticks indicating critical values at the 0.05-level, tˆact and -tˆact
rug(c(-1.96, 1.96), ticksize
= 0.145, lwd = 2, col = "darkred")
rug(c(-tact, tact), ticksize
= -0.0451, lwd = 2, col = "darkgreen")
Calculating the p−value of a Two−sided Test when tact =−4.75
t
−4.75
−1.96
0.00
1.96
4.75
0.025 = 
α
2
0.025 = 
α
2
−|tact|
|tact|
The p-Value is the area under the curve to left of −4.75 plus the area under the curve to the right of
4.75. As we already know from the calculations above, this value is very small.
5.2
Confidence Intervals for Regression Coefficients
As we already know, estimates of the regression coefficients β0 and β1 are subject to sampling uncertainty,
see Chapter 4. Therefore, we will never exactly estimate the true value of these parameters from sample
