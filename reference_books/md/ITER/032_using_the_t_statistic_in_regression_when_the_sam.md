# Hypothesis Tests and Confidence Intervals in SLR Model > Using the t-Statistic in Regression when the Sample Size Is Small

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 123-125. Cite as [ITER/032_using_the_t_statistic_in_regression_when_the_sam.md p.N].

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

<!-- p.124 -->
CHAPTER 5. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN SLR MODEL
123
# initialize two vectors
beta_0 <- c()
beta_1 <- c()
# loop sampling / estimation / t statistics
for (i in 1:10000) {
X <- runif(20, 0, 20)
Y <- rnorm(n = 20, mean = X)
reg <- summary(lm(Y ~ X))
beta_0[i] <- (reg$coefficients[1, 1] - 0)/(reg$coefficients[1, 2])
beta_1[i] <- (reg$coefficients[2, 1] - 1)/(reg$coefficients[2, 2])
}
# plot the distributions and compare with t_18 density:
# divide plotting area
par(mfrow = c(1, 2))
# plot the simulated density of beta_0
plot(density(beta_0),
lwd = 2 ,
main = expression(widehat(beta)[0]),
xlim = c(-4, 4),
ylim=c(0,0.5))
# add the t_18 density to the plot
curve(dt(x, df = 18),
add = T,
col = "red",
lwd = 2,
lty = 2)
# plot the simulated density of beta_1
plot(density(beta_1),
lwd = 2,
main = expression(widehat(beta)[1]),
xlim = c(-4, 4),
ylim=c(0,0.5))
# add the t_18 density to the plot
curve(dt(x, df = 18),
add = T,
col = "red",
lwd = 2,
lty = 2)

<!-- p.125 -->
CHAPTER 5. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN SLR MODEL
124
−4
−2
0
2
4
0.0
0.2
0.4
β0
N = 10000   Bandwidth = 0.1488
Density
−4
−2
0
2
4
0.0
0.2
0.4
β1
N = 10000   Bandwidth = 0.1475
Density
The outcomes are consistent with our expectations: the empirical distributions of both the estimators
seem to track the theoretical t18 distribution quite closely.
5.7
Exercises
This interactive part of the book is only available in the HTML version.
