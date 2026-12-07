# Hypothesis Tests and Confidence Intervals in SLR Model > The Gauss-Markov Theorem

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 120-123. Cite as [ITER/031_the_gauss_markov_theorem.md p.N].

<!-- p.120 -->
CHAPTER 5. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN SLR MODEL
119
#> [1] FALSE
This is a good example of what can go wrong if we ignore heteroskedasticity: for the data set at hand
the default method rejects the null hypothesis β1 = 1 although it is true. When using the robust
standard error formula the test does not reject the null. Of course, we could think this might just be
a coincidence and both tests do equally well in maintaining the type I error rate of 5%. This can be
further investigated by computing Monte Carlo estimates of the rejection frequencies of both tests on
the basis of a large number of random samples. We proceed as follows:
• initialize vectors t and t.rob.
• Using a for() loop, we generate 10000 heteroskedastic random samples of size 1000, estimate
the regression model and check whether the tests falsely reject the null at the level of 5% using
comparison operators. The results are stored in the respective vectors t and t.rob.
• After the simulation, we compute the fraction of false rejections for both tests.
# initialize vectors t and t.rob
t <- c()
t.rob <- c()
# loop sampling and estimation
for (i in 1:10000) {
# sample data
X <- 1:1000
Y <- rnorm(n = 1000, mean = X, sd = 0.6 * X)
# estimate regression model
reg <- lm(Y ~ X)
# homoskedasdicity-only significance test
t[i] <- linearHypothesis(reg, "X = 1")$'Pr(>F)'[2] < 0.05
# robust significance test
t.rob[i] <- linearHypothesis(reg, "X = 1", white.adjust = "hc1")$'Pr(>F)'[2] < 0.05
}
# compute the fraction of false rejections
round(cbind(t = mean(t), t.rob = mean(t.rob)), 3)
#>
t t.rob
#> [1,] 0.073
0.05
These results reveal the increased risk of falsely rejecting the null using the homoskedasticity-only
standard error for the testing problem at hand: with the common standard error, 7.28% of all tests
falsely reject the null hypothesis. In contrast, with the robust test statistic we are closer to the nominal
level of 5%.
5.5
The Gauss-Markov Theorem
When estimating regression models, we know that the results of the estimation procedure are random.
However, when using unbiased estimators, at least on average, we estimate the true parameter. When
comparing different unbiased estimators, it is therefore interesting to know which one has the highest

<!-- p.121 -->
CHAPTER 5. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN SLR MODEL
120
precision: being aware that the likelihood of estimating the exact value of the parameter of interest
is 0 in an empirical application, we want to make sure that the likelihood of obtaining an estimate
very close to the true value is as high as possible. This means we want to use the estimator with the
lowest variance of all unbiased estimators, provided we care about unbiasedness. The Gauss-Markov
theorem states that, in the class of conditionally unbiased linear estimators, the OLS estimator has this
property under certain conditions.
Key Concept 5.5
The Gauss-Markov Theorem for ˆβ1
Suppose that the assumptions made in Key Concept 4.3 hold and that the errors are
homoskedastic.
The OLS estimator is the best (in the sense of smallest variance) linear
conditionally unbiased estimator (BLUE) in this setting.
Let us have a closer look at what this means:
• Estimators of β1 that are linear functions of the Y1, . . . , Yn and that are unbiased condi-
tionally on the regressor X1, . . . , Xn can be written as
∼
β1 =
n
X
i=1
aiYi.
where the ai are weights that are allowed to depend on the Xi but not on the Yi.
• We already know that
∼
β1 has a sampling distribution:
∼
β1 is a linear function of the Yi
which are random variables. If now
E(
∼
β1|X1, . . . , Xn) = β1,
∼
β1 is a linear unbiased estimator of β1, conditionally on the X1, . . . , Xn.
• We may ask if
∼
β1 is also the best estimator in this class, i.e., the most efficient one of
all linear conditionally unbiased estimators where most efficient means smallest variance.
The weights ai play an important role here and it turns out that OLS uses just the right
weights to have the BLUE property.
Simulation Study: BLUE Estimator
Consider the case of a regression of Yi, . . . , Yn only on a constant. Here, the Yi are assumed to be a
random sample from a population with mean µ and variance σ2. The OLS estimator in this model is
simply the sample mean, see Chapter 3.2.
ˆβ1 =
n
X
i=1
1
n
|{z}
=ai
Yi.
(5.4)
Clearly, each observation is weighted by
ai = 1
n,
and we also know that Var(ˆβ1) = σ2
n .

<!-- p.122 -->
CHAPTER 5. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN SLR MODEL
121
We now use R to conduct a simulation study that demonstrates what happens to the variance of (5.4)
if different weights
wi = 1 ± ϵ
n
are assigned to either half of the sample Y1, . . . , Yn instead of using 1
n, the OLS weights.
# set sample size and number of repetitions
n <- 100
reps <- 1e5
# choose epsilon and create a vector of weights as defined above
epsilon <- 0.8
w <- c(rep((1 + epsilon) / n, n / 2),
rep((1 - epsilon) / n, n / 2) )
# draw a random sample y_1,...,y_n from the standard normal distribution,
# use both estimators 1e5 times and store the result in the vectors 'ols' and
# 'weightedestimator'
ols <- rep(NA, reps)
weightedestimator <- rep(NA, reps)
for (i in 1:reps) {
y <- rnorm(n)
ols[i] <- mean(y)
weightedestimator[i] <- crossprod(w, y)
}
# plot kernel density estimates of the estimators' distributions:
# OLS
plot(density(ols),
col = "red",
lwd = 2,
main = "Density of OLS and Weighted Estimator",
xlab = "Estimates")
# weighted
lines(density(weightedestimator),
col = "steelblue",
lwd = 2)
# add a dashed line at 0 and add a legend to the plot
abline(v = 0, lty = 2)
legend('topright',
c("OLS", "Weighted"),
col = c("red", "steelblue"),
lwd = 2)

<!-- p.123 -->
CHAPTER 5. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN SLR MODEL
122
−0.4
−0.2
0.0
0.2
0.4
0
1
2
3
4
Density of OLS and Weighted Estimator
Estimates
Density
OLS
Weighted
What conclusion can we draw from the result?
• Both estimators seem to be unbiased: the means of their estimated distributions are zero.
• The estimator using weights that deviate from those implied by OLS is less efficient than the
OLS estimator: there is higher dispersion when weights are wi = 1±0.8
100
instead of wi =
1
100 as
required by the OLS solution.
Hence, the simulation results support the Gauss-Markov Theorem.
5.6
Using the t-Statistic in Regression when the Sample Size
Is Small
The three OLS assumptions discussed in Chapter 4 (see Key Concept 4.3) are the foundation for
the results on the large sample distribution of the OLS estimators in the simple regression model.
What can be said about the distribution of the estimators and their t-statistics when the sample
size is small and the population distribution of the data is unknown? Provided that the three least
squares assumptions hold and the errors are normally distributed and homoskedastic (we refer to
these conditions as the homoskedastic normal regression assumptions), we have normally distributed
estimators and t-distributed test statistics in small samples.
Recall the definition of a t-distributed variable
Z
p
W/M
∼tM,
where Z is a standard normal random variable, W is χ2 distributed with M degrees of freedom and Z
and W are independent. See section 5.6 in the book for a more detailed discussion of the small sample
distribution of t-statistics in regression methods.
Let us simulate the distribution of regression t-statistics based on a large number of small random
samples, say n = 20, and compare the simulated distributions to the theoretical distributions which
should be t18, the t-distribution with 18 degrees of freedom (recall that DF = n −k −1).
