# Regression Models with Multiple Regressors > The Distribution of the OLS Estimators in Multiple Regression

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 140-143. Cite as [ITER/039_the_distribution_of_the_ols_estimators_in_multip.md p.N].

<!-- p.140 -->
CHAPTER 6. REGRESSION MODELS WITH MULTIPLE REGRESSORS
139
# initialize vectors of coefficients
coefs1 <- cbind("hat_beta_1" = numeric(10000), "hat_beta_2" = numeric(10000))
coefs2 <- coefs1
# set seed
set.seed(1)
# loop sampling and estimation
for (i in 1:10000) {
# for cov(X_1,X_2) = 0.25
X <- rmvnorm(n, c(0, 0), sigma = cbind(c(10, 2.5), c(2.5, 10)))
u <- rnorm(n, sd = 5)
Y <- 5 + 2.5 * X[, 1] + 3 * X[, 2] + u
coefs1[i, ] <- lm(Y ~ X[, 1] + X[, 2])$coefficients[-1]
# for cov(X_1,X_2) = 0.85
X <- rmvnorm(n, c(0, 0), sigma = cbind(c(10, 8.5), c(8.5, 10)))
Y <- 5 + 2.5 * X[, 1] + 3 * X[, 2] + u
coefs2[i, ] <- lm(Y ~ X[, 1] + X[, 2])$coefficients[-1]
}
# obtain variance estimates
diag(var(coefs1))
#> hat_beta_1 hat_beta_2
#> 0.05674375 0.05712459
diag(var(coefs2))
#> hat_beta_1 hat_beta_2
#>
0.1904949
0.1909056
We are interested in the variances which are the diagonal elements. We see that due to the high
collinearity, the variances of ˆβ1 and ˆβ2 have more than tripled, meaning it is more difficult to precisely
estimate the true coefficients.
6.5
The Distribution of the OLS Estimators in Multiple Re-
gression
As in simple linear regression, different samples will produce different values of the OLS estimators
in the multiple regression model. Again, this variation leads to uncertainty of those estimators which
we seek to describe using their sampling distribution(s). In short, if the assumption made in Key
Concept 6.4 hold, the large sample distribution of ˆβ0, ˆβ1, . . . , ˆβk become multivariate normal such that
the individual estimators themselves are also normally distributed. Key Concept 6.5 summarizes the
corresponding statements made in Chapter 6.6 of the book. A more technical derivation of these results
can be found in Chapter 18 of the book.

<!-- p.141 -->
CHAPTER 6. REGRESSION MODELS WITH MULTIPLE REGRESSORS
140
Key Concept 6.5
Large-sample distribution of ˆβ0, ˆβ1, . . . , ˆβk
If the least squares assumptions in the multiple regression model (see Key Concept 6.4) hold,
then, in large samples, the OLS estimators ˆβ0, ˆβ1, . . . , ˆβk are jointly normally distributed. We
also say that their joint distribution is multivariate normal. Further, each ˆβj is distributed as
N(βj, σ2
βj).
Essentially, Key Concept 6.5 states that, if the sample size is large, we can approximate the individual
sampling distributions of the coefficient estimators by specific normal distributions and their joint
sampling distribution by a multivariate normal distribution.
How can we use R to get an idea of what the joint PDF of the coefficient estimators in multiple regression
model looks like? When estimating a model on some data, we end up with a set of point estimates that
do not reveal much information on the joint density of the estimators. However, with a large number
of estimations using repeatedly randomly sampled data from the same population, we can generate a
large set of point estimates that allows us to plot an estimate of the joint density function.
The approach to do this in R is a follows:
• Generate 10000 random samples of size 50 using the DGP
Yi = 5 + 2.5 · X1i + 3 · X2i + ui
where the regressors X1i and X2i are sampled for each observation as
Xi = (X1i, X2i) ∼N
0
0

,
10
2.5
2.5
10

and
ui ∼N(0, 5)
is an error term.
• For each of the 10000 simulated sets of sample data, we estimate the model
Yi = β0 + β1X1i + β2X2i + ui
and save the coefficient estimates ˆβ1 and ˆβ2.
• We compute a density estimate of the joint distribution of ˆβ1 and ˆβ2 in the model above using
the function kde2d() from the package MASS, see ?MASS. This estimate is then plotted using the
function persp().
# load packages
library(MASS)
library(mvtnorm)
# set sample size
n <- 50
# initialize vector of coefficients
coefs <- cbind("hat_beta_1" = numeric(10000), "hat_beta_2" = numeric(10000))
# set seed for reproducibility
set.seed(1)

<!-- p.142 -->
CHAPTER 6. REGRESSION MODELS WITH MULTIPLE REGRESSORS
141
# loop sampling and estimation
for (i in 1:10000) {
X <- rmvnorm(n, c(50, 100), sigma = cbind(c(10, 2.5), c(2.5, 10)))
u <- rnorm(n, sd = 5)
Y <- 5 + 2.5 * X[, 1] + 3 * X[, 2] + u
coefs[i,] <- lm(Y ~ X[, 1] + X[, 2])$coefficients[-1]
}
# compute density estimate
kde <- kde2d(coefs[, 1], coefs[, 2])
# plot density estimate
persp(kde,
theta = 310,
phi = 30,
xlab = "beta_1",
ylab = "beta_2",
zlab = "Est. Density",
main = "2D Kernel Density Estimate")
beta_1
beta_2
Est. Density
2D Kernel Density Estimate
From the plot above we can see that the density estimate has some similarity to a bivariate normal
distribution (see Chapter 2) though it is not very pretty and probably a little rough. Furthermore, there
is a correlation between the estimates such that ρ̸ = 0 in (2.1). Also, the distribution’s shape deviates
from the symmetric bell shape of the bivariate standard normal distribution and has an elliptical surface
area instead.
# estimate the correlation between estimators
cor(coefs[, 1], coefs[, 2])
#> [1] -0.2503028
Where does this correlation come from? Notice that, due to the way we generated the data, correlation
between the regressors X1 and X2 appears. Correlation between the regressors in a multiple regression
model always translates into correlation between the estimators (see Appendix 6.2 of the book). In our
case, the positive correlation between X1 and X2 translates to negative correlation between ˆβ1 and
ˆβ2. To get a better idea of the distribution you can vary the point of view in the subsequent smooth

<!-- p.143 -->
CHAPTER 6. REGRESSION MODELS WITH MULTIPLE REGRESSORS
142
interactive 3D plot of the same density estimate used for plotting with persp(). Here you can see that
the shape of the distribution is somewhat stretched due to ρ = −0.20 and it is also apparent that both
estimators are unbiased since their joint density seems to be centered close to the true parameter vector
(β1, β2) = (2.5, 3).
This interactive part of the book is only available in the HTML version.
6.6
Exercises
This interactive part of the book is only available in the HTML version.
