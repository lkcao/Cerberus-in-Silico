# A Review of Statistics using R > Scatterplots, Sample Covariance and Sample Correlation

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 72-75. Cite as [ITER/017_scatterplots_sample_covariance_and_sample_correl.md p.N].

<!-- p.72 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
71
suggest that there is a gender gap in earnings. Note that we can reject the null hypothesis that the
gap is zero for all periods. Further, estimates of the gap and bounds of the 95% confidence intervals
indicate that the gap has been quite stable in the recent past.
3.7
Scatterplots, Sample Covariance and Sample Correlation
A scatter plot represents two dimensional data, for example n observations on Xi and Yi, by points in
a coordinate system. It is very easy to generate scatter plots using the plot() function in R. Let us
generate some artificial data on age and earnings of workers and plot it.
# set random seed
set.seed(123)
# generate dataset
X <- runif(n = 100,
min = 18,
max = 70)
Y <- X + rnorm(n=100, 50, 15)
# plot observations
plot(X,
Y,
type = "p",
main = "A Scatterplot of X and Y",
xlab = "Age",
ylab = "Earnings",
col = "steelblue",
pch = 19)
20
30
40
50
60
70
40
60
80
120
A Scatterplot of X and Y
Age
Earnings
The plot shows positive correlation between age and earnings. This is in line with the notion that older
workers earn more than those who joined the working population recently.

<!-- p.73 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
72
Sample Covariance and Correlation
By now you should be familiar with the concepts of variance and covariance. If not, we recommend
you to work your way through Chapter 2 of the book.
Just like the variance, covariance and correlation of two variables are properties that relate to the
(unknown) joint probability distribution of these variables. We can estimate covariance and correlation
by means of suitable estimators using a sample (Xi, Yi), i = 1, . . . , n.
The sample covariance
sXY =
1
n −1
n
X
i=1
(Xi −X)(Yi −Y )
is an estimator for the population variance of X and Y whereas the sample correlation
rXY = sXY
sXsY
can be used to estimate the population correlation, a standardized measure for the strength of the
linear relationship between X and Y . See Chapter 3.7 in the book for a more detailed treatment of
these estimators.
As for variance and standard deviation, these estimators are implemented as R functions in the stats
package. We can use them to estimate population covariance and population correlation of the artificial
data on age and earnings.
# compute sample covariance of X and Y
cov(X, Y)
#> [1] 213.934
# compute sample correlation between X and Y
cor(X, Y)
#> [1] 0.706372
# an equivalent way to compute the sample correlation
cov(X, Y) / (sd(X) * sd(Y))
#> [1] 0.706372
The estimates indicate that X and Y are moderately correlated.
The next code chunk uses the function mvnorm() from package MASS (Ripley, 2023) to generate bivariate
sample data with different degrees of correlation.
library(MASS)
# set random seed
set.seed(1)
# positive correlation (0.81)
example1 <- mvrnorm(100,
mu = c(0, 0),
Sigma = matrix(c(2, 2, 2, 3), ncol = 2),
empirical = TRUE)
# negative correlation (-0.81)

<!-- p.74 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
73
example2 <- mvrnorm(100,
mu = c(0, 0),
Sigma = matrix(c(2, -2, -2, 3), ncol = 2),
empirical = TRUE)
# no correlation
example3 <- mvrnorm(100,
mu = c(0, 0),
Sigma = matrix(c(1, 0, 0, 1), ncol = 2),
empirical = TRUE)
# no correlation (quadratic relationship)
X <- seq(-3, 3, 0.01)
Y <- - Xˆ2 + rnorm(length(X))
example4 <- cbind(X, Y)
# divide plot area as 2-by-2 array
par(mfrow = c(2, 2))
# plot datasets
plot(example1, col = "steelblue", pch = 20, xlab = "X", ylab = "Y",
main = "Correlation = 0.81")
plot(example2, col = "steelblue", pch = 20, xlab = "X", ylab = "Y",
main = "Correlation = -0.81")
plot(example3, col = "steelblue", pch = 20, xlab = "X", ylab = "Y",
main = "Correlation = 0")
plot(example4, col = "steelblue", pch = 20, xlab = "X", ylab = "Y",
main = "Correlation = 0")

<!-- p.75 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
74
−3
−2
−1
0
1
2
−4
−2
0
2
Correlation = 0.81
X
Y
−4
−2
0
2
−4
−2
0
2
4
Correlation = −0.81
X
Y
−2
−1
0
1
2
−3
−2
−1
0
1
2
Correlation = 0
X
Y
−3
−2
−1
0
1
2
3
−10
−8
−6
−4
−2
0
2
Correlation = 0
X
Y
3.8
Exercises
This interactive part of the book is only available in the HTML version.
