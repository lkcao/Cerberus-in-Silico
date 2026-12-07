# Linear Regression with One Regressor > The Least Squares Assumptions

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 86-91. Cite as [ITER/023_the_least_squares_assumptions.md p.N].

<!-- p.86 -->
CHAPTER 4. LINEAR REGRESSION WITH ONE REGRESSOR
85
explains little of the variance in score, and much of the variation in test scores remains unexplained
(cf. Figure 4.3 of the book).
The SER is called Residual standard error and equals 18.58. The unit of the SER is the same as the
unit of the dependent variable. That is, on average the deviation of the actual achieved test score and
the regression line is 18.58 points.
Now, let us check whether summary() uses the same definitions for R2 and SER as we do when
computing them manually.
# compute Rˆ2 manually
SSR <- sum(mod_summary$residualsˆ2)
TSS <- sum((score - mean(score))ˆ2)
R2 <- 1 - SSR/TSS
# print the value to the console
R2
#> [1] 0.05124009
# compute SER manually
n <- nrow(CASchools)
SER <- sqrt(SSR / (n-2))
# print the value to the console
SER
#> [1] 18.58097
We find that the results coincide. Note that the values provided by summary() are rounded to two
decimal places.
4.4
The Least Squares Assumptions
OLS performs well under a quite broad variety of different circumstances. However, there are some
assumptions which need to be satisfied in order to ensure that the estimates are normally distributed
in large samples (we discuss this in Chapter 4.5).
Key Concept 4.3
The Least Squares Assumptions
Yi = β0 + β1Xi + ui, i = 1, . . . , n
where
1. The error term ui has conditional mean zero given Xi: E(ui|Xi) = 0.
2. (Xi, Yi), i = 1, . . . , n are independent and identically distributed (i.i.d.) draws from their
joint distribution.
3. Large outliers are unlikely: Xi and Yi have nonzero finite fourth moments.
Assumption 1: The Error Term has Conditional Mean of Zero
This means that no matter which value we choose for X, the error term u must not show any systematic
pattern and must have a mean of 0. Consider the case that, unconditionally, E(u) = 0, but for low and
high values of X, the error term tends to be positive and for midrange values of X the error tends to

<!-- p.87 -->
CHAPTER 4. LINEAR REGRESSION WITH ONE REGRESSOR
86
be negative. We can use R to construct such an example. To do so we generate our own data using R’s
built-in random number generators.
We will use the following functions:
• runif() - generates uniformly distributed random numbers.
• rnorm() - generates normally distributed random numbers.
• predict() - does predictions based on the results of model fitting functions like lm().
• lines() - adds line segments to an existing plot.
We start by creating a vector containing values that are uniformly distributed on the interval [−5, 5].
This can be done with the function runif(). We also need to simulate the error term. For this we
generate normally distributed random numbers with a mean of 0 and a variance of 1 using rnorm().
The Y values are obtained as a quadratic function of the X values and the error.
After generating the data we estimate both a simple regression model and a quadratic model that
also includes the regressor X2 (this is a multiple regression model, see Chapter 6). Finally, we plot
the simulated data and add the estimated regression line of a simple regression model as well as the
predictions made with a quadratic model to compare the fit graphically.
# set a seed to make the results reproducible
set.seed(321)
# simulate the data
X <- runif(50, min = -5, max = 5)
u <- rnorm(50, sd = 1)
# the true relation
Y <- Xˆ2 + 2 * X + u
# estimate a simple regression model
mod_simple <- lm(Y ~ X)
# estimate a quadratic regression model
mod_quadratic <- lm( Y ~ X + I(Xˆ2))
# predict using a quadratic model
prediction <- predict(mod_quadratic, data.frame(X = sort(X)))
# plot the results
plot( Y ~ X, col = "black", pch = 20, xlab = "X", ylab = "Y")
abline( mod_simple, col = "blue",lwd=2)
#red line = incorrect linear regression (this violates the first OLS assumption)
lines( sort(X), prediction,col="red",lwd=2)
legend("topleft",
legend = c("Simple Regression Model",
"Quadratic Model"),
cex = 1,
lty = 1,
col = c("blue","red"))

<!-- p.88 -->
CHAPTER 4. LINEAR REGRESSION WITH ONE REGRESSOR
87
−4
−2
0
2
4
0
10
20
30
X
Y
Simple Regression Model
Quadratic Model
The plot above shows what is meant by E(ui|Xi) = 0 and why it does not hold for the linear model:
Using the quadratic model (represented by the black curve) we see that there are no systematic
deviations of the observation from the predicted relation. It is credible that the assumption is not
violated when such a model is employed. However, using a simple linear regression model we see that
the assumption is probably violated as E(ui|Xi) varies with the Xi.
Assumption 2: Independently and Identically Distributed Data
Most sampling schemes used when collecting data from populations produce i.i.d.-samples. For example,
we can use R’s random number generator to randomly select student IDs from a university’s enrollment
list and record age X and earnings Y of the corresponding students. This is a typical example of simple
random sampling and ensures that all the (Xi, Yi) are drawn randomly from the same population.
A prominent example where the i.i.d. assumption is not fulfilled is time series data where we have
observations on the same unit over time. For example, take X as the number of workers in a production
company over time. Due to business transformations, the company cuts jobs periodically by a specific
share but there are also some non-deterministic influences that relate to economics, politics etc. Using
R we can easily simulate such a process and plot it.
We start the series with a total of 5000 workers and simulate the reduction of employment with an
autoregressive process that exhibits a downward movement in the long-run and has normally distributed
errors:1
employmentt = −50 + 0.98 · employmentt−1 + ut.
# set seed
set.seed(123)
# generate a date vector
Date <- seq(as.Date("1951/1/1"), as.Date("2000/1/1"), "years")
# initialize the employment vector
X <- c(5000, rep(NA, length(Date)-1))
# generate time series observations with random influences
1See Chapter 14 for more on autoregressive processes and time series analysis in general.

<!-- p.89 -->
CHAPTER 4. LINEAR REGRESSION WITH ONE REGRESSOR
88
for (t in 2:length(Date)) {
X[t] <- -50 + 0.98 * X[t-1] + rnorm(n = 1, sd = 200)
}
#plot the results
plot(x = Date,
y = X,
type = "l",
col = "steelblue",
ylab = "Workers",
xlab = "Time",
lwd=2)
1960
1980
2000
1000
3000
5000
Time
Workers
It is evident that the observations on the number of employees cannot be independent in this example:
the level of today’s employment is correlated with tomorrow’s employment level. Thus, the i.i.d.
assumption is violated.
Assumption 3: Large Outliers are Unlikely
It is easy to come up with situations where extreme observations, i.e., observations that deviate
considerably from the usual range of the data, may occur. Such observations are called outliers.
Technically speaking, assumption 3 requires that X and Y have a finite kurtosis.2
Common cases where we want to exclude or (if possible) correct such outliers is when they are apparently
typos, conversion errors or measurement errors. Even if it seems like extreme observations have been
recorded correctly, it is advisable to exclude them before estimating a model since OLS suffers from
sensitivity to outliers.
What does this mean? One can show that extreme observations receive heavy weighting in the estimation
of the unknown regression coefficients when using OLS. Therefore, outliers can lead to strongly distorted
estimates of regression coefficients. To get a better impression of this issue, consider the following
application where we have placed some sample data on X and Y which are highly correlated. The
2See Chapter 4.4 of the book.

<!-- p.90 -->
CHAPTER 4. LINEAR REGRESSION WITH ONE REGRESSOR
89
relation between X and Y seems to be explained pretty well by the plotted regression line: all of the
white data points lie close to the red regression line and we have R2 = 0.92.
Now go ahead and add a further observation at, say, (18.2). This observation clearly is an outlier. The
result is quite striking: the estimated regression line differs greatly from the one we adjudged to fit the
data well. The slope is heavily downward biased and R2 decreased to a mere 29%! Double-click inside
the coordinate system to reset the app. Feel free to experiment. Choose different coordinates for the
outlier or add additional ones.
The following code roughly reproduces what is shown in figure 4.5 in the book. As done above we use
sample data generated using R’s random number functions rnorm() and runif(). We estimate two
simple regression models, one based on the original data set and another using a modified set where one
observation is changed to be an outlier and then plot the results. In order to understand the complete
code you should be familiar with the function sort() which sorts the entries of a numeric vector in
ascending order.
# set seed
set.seed(123)
# generate the data
X <- sort(runif(10, min = 30, max = 70))
Y <- rnorm(10 , mean = 200, sd = 50)
Y[9] <- 2000
# fit model with outlier
fit <- lm(Y ~ X)
# fit model without outlier
fitWithoutOutlier <- lm(Y[-9] ~ X[-9])
# plot the results
plot(Y ~ X,pch=20)
abline(fit,lwd=2,col="blue")
abline(fitWithoutOutlier, col = "red",lwd=2)
legend("topleft",
legend = c("Model with Outlier",
"Model without Outlier"),
cex = 1,
lty = 1,
col = c("blue","red"))

<!-- p.91 -->
CHAPTER 4. LINEAR REGRESSION WITH ONE REGRESSOR
90
35
40
45
50
55
60
65
500
1500
X
Y
Model with Outlier
Model without Outlier
4.5
The Sampling Distribution of the OLS Estimator
Because ˆβ0 and ˆβ1 are computed from a sample, the estimators themselves are random variables with a
probability distribution — the so-called sampling distribution of the estimators — which describes the
values they could take on over different samples. Although the sampling distribution of ˆβ0 and ˆβ1 can
be complicated when the sample size is small and generally changes with the number of observations,
n, it is possible, provided the assumptions discussed in the book are valid, to make certain statements
about it that hold for all n. In particular
E(ˆβ0) = β0 and E(ˆβ1) = β1,
that is, ˆβ0 and ˆβ1 are unbiased estimators of β0 and β1, the true parameters. If the sample is sufficiently
large, by the central limit theorem the joint sampling distribution of the estimators is well approximated
by the bivariate normal distribution (2.1). This implies that the marginal distributions are also normal
in large samples. Core facts on the large-sample distributions of ˆβ0 and ˆβ1 are presented in Key Concept
4.4.
