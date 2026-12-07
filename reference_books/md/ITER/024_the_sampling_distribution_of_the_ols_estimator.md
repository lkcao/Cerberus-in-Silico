# Linear Regression with One Regressor > The Sampling Distribution of the OLS Estimator

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 91-99. Cite as [ITER/024_the_sampling_distribution_of_the_ols_estimator.md p.N].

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

<!-- p.92 -->
CHAPTER 4. LINEAR REGRESSION WITH ONE REGRESSOR
91
Key Concept 4.4
Large Sample Distribution of ˆβ0 and ˆβ1
If the least squares assumptions in Key Concept 4.3 hold, then in large samples ˆβ0 and ˆβ1 have
a joint normal sampling distribution. The large sample normal distribution of ˆβ1 is N(β1, σ2
ˆβ1),
where the variance of the distribution, σ2
ˆβ1, is
σ2
ˆβ1 = 1
n
V ar [(Xi −µX) ui]
[V ar (Xi)]2
.
(4.4)
The large sample normal distribution of ˆβ0 is N(β0, σ2
ˆβ0) with
σ2
ˆβ0 = 1
n
V ar (Hiui)
[E (H2
i )]2
, where Hi = 1 −

µX
E (X2
i )

Xi.
(4.5)
The interactive simulation below continuously generates random samples (Xi, Yi) of 200 obser-
vations where E(Y |X) = 100 + 3X, estimates a simple regression model, stores the estimate of
the slope β1 and visualizes the distribution of the bβ1s observed so far using a histogram. The
idea here is that for a large number of bβ1s, the histogram gives a good approximation of the
sampling distribution of the estimator. By decreasing the time between two sampling iterations,
it becomes clear that the shape of the histogram approaches the characteristic bell shape of a
normal distribution centered at the true slope of 3.
This interactive part of the book is only available in the HTML version.
Simulation Study 1
Whether the statements of Key Concept 4.4 really hold can also be verified using R. For this we first
build our own population of 100000 observations in total. To do this we need values for the independent
variable X, for the error term u, and for the parameters β0 and β1. With these combined in a simple
regression model, we compute the dependent variable Y . In our example we generate the numbers Xi,
i = 1, . . . ,100000 by drawing a random sample from a uniform distribution on the interval [0, 20]. The
realizations of the error terms ui are drawn from a standard normal distribution with parameters µ = 0
and σ2 = 100 (note that rnorm() requires σ as input for the argument sd, see ?rnorm). Furthermore
we chose β0 = −2 and β1 = 3.5 so the true model is
Yi = −2 + 3.5 · Xi.
Finally, we store the results in a data.frame.
# simulate data
N <- 100000
X <- runif(N, min = 0, max = 20)
u <- rnorm(N, sd = 10)
# population regression
Y <- -2 + 3.5 * X + u
population <- data.frame(X, Y)
From now on we will consider the previously generated data as the true population (which of course
would be unknown in a real world application, otherwise there would be no reason to draw a random
sample in the first place). The knowledge about the true population and the true relationship between

<!-- p.93 -->
CHAPTER 4. LINEAR REGRESSION WITH ONE REGRESSOR
92
Y and X can be used to verify the statements made in Key Concept 4.4.
First, let us calculate the true variances σ2
ˆβ0 and σ2
ˆβ1 for a randomly drawn sample of size n = 100.
# set sample size
n <- 100
# compute the variance of beta_hat_0
H_i <- 1 - mean(X) / mean(Xˆ2) * X
var_b0 <- var(H_i * u) / (n * mean(H_iˆ2)ˆ2 )
# compute the variance of hat_beta_1
var_b1 <- var( ( X - mean(X) ) * u ) / (n * var(X)ˆ2)
# print variances to the console
var_b0
#> [1] 4.045066
var_b1
#> [1] 0.03018694
Now let us assume that we do not know the true values of β0 and β1 and that it is not possible to
observe the whole population. However, we can observe a random sample of n observations. Then,
it would not be possible to compute the true parameters but we could obtain estimates of β0 and β1
from the sample data using OLS. However, we know that these estimates are outcomes of random
variables themselves since the observations are randomly sampled from the population. Key Concept
4.4 describes their distributions for large n. When drawing a single sample of size n it is not possible to
make any statement about these distributions. Things change if we repeat the sampling scheme many
times and compute the estimates for each sample: using this procedure we simulate outcomes of the
respective distributions.
To achieve this in R, we employ the following approach:
• We assign the number of repetitions, say 10000, to reps and then initialize a matrix fit where
the estimates obtained in each sampling iteration shall be stored row-wise. Thus fit has to be a
matrix of dimensions reps×2.
• In the next step we draw reps random samples of size n from the population and obtain the OLS
estimates for each sample. The results are stored as row entries in the outcome matrix fit. This
is done using a for() loop.
• At last, we estimate variances of both estimators using the sampled outcomes and plot histograms
of the latter. We also add a plot of the density functions belonging to the distributions that
follow from Key Concept 4.4. The function bquote() is used to obtain math expressions in the
titles and labels of both plots. See ?bquote.
# set repetitions and sample size
n <- 100
reps <- 10000
# initialize the matrix of outcomes
fit <- matrix(ncol = 2, nrow = reps)
# loop sampling and estimation of the coefficients
for (i in 1:reps){
sample <- population[sample(1:N, n), ]
fit[i, ] <- lm(Y ~ X, data = sample)$coefficients

<!-- p.94 -->
CHAPTER 4. LINEAR REGRESSION WITH ONE REGRESSOR
93
}
# compute variance estimates using outcomes
var(fit[, 1])
#> [1] 4.186832
var(fit[, 2])
#> [1] 0.03096199
# divide plotting area as 1-by-2 array
par(mfrow = c(1, 2))
# plot histograms of beta_0 estimates
hist(fit[, 1],
cex.main = 0.8,
main = bquote(The ~ Distribution
~ of ~ 10000 ~ beta[0] ~ Estimates),
xlab = bquote(hat(beta)[0]),
freq = F)
# add true distribution to plot
curve(dnorm(x,
-2,
sqrt(var_b0)),
add = T,
col = "darkred",lwd=2)
# plot histograms of beta_hat_1
hist(fit[, 2],
cex.main = 0.8,
main = bquote(The ~ Distribution
~ of ~ 10000 ~ beta[1] ~ Estimates),
xlab = bquote(hat(beta)[1]),
freq = F)
# add true distribution to plot
curve(dnorm(x,
3.5,
sqrt(var_b1)),
add = T,
col = "darkred",lwd=2)

<!-- p.95 -->
CHAPTER 4. LINEAR REGRESSION WITH ONE REGRESSOR
94
The Distribution of 10000 β0 Estimates
β^
0
Density
−10
−5
0
5
0.00
0.10
0.20
The Distribution of 10000 β1 Estimates
β^
1
Density
2.8
3.2
3.6
4.0
0.0
0.5
1.0
1.5
2.0
Our variance estimates support the statements made in Key Concept 4.4, coming close to the theoretical
values. The histograms suggest that the distributions of the estimators can be well approximated by
the respective theoretical normal distributions stated in Key Concept 4.4.
Simulation Study 2
A further result implied by Key Concept 4.4 is that both estimators are consistent, i.e., they converge
in probability to the true parameters we are interested in. This is because they are asymptotically
unbiased and their variances converge to 0 as n increases. We can check this by repeating the simulation
above for a sequence of increasing sample sizes. This means we no longer assign the sample size but a
vector of sample sizes: n <- c(...). Let us look at the distributions of β1. The idea here is to add an
additional call for for() to the code. This is done in order to loop over the vector of sample sizes n.
For each of the sample sizes we carry out the same simulation as before but plot a density estimate for
the outcomes of each iteration over n. Notice that we have to change n to n[j] in the inner loop to
ensure that the jth element of n is used. In the simulation, we use sample sizes of 100, 250, 1000 and
3000. Consequently we have a total of four distinct simulations using different sample sizes.
# set seed for reproducibility
set.seed(1)
# set repetitions and the vector of sample sizes
reps <- 1000
n <- c(100, 250, 1000, 3000)
# initialize the matrix of outcomes
fit <- matrix(ncol = 2, nrow = reps)
# divide the plot panel in a 2-by-2 array
par(mfrow = c(2, 2))
# loop sampling and plotting
# outer loop over n
for (j in 1:length(n)) {

<!-- p.96 -->
CHAPTER 4. LINEAR REGRESSION WITH ONE REGRESSOR
95
# inner loop: sampling and estimating of the coefficients
for (i in 1:reps){
sample <- population[sample(1:N, n[j]), ]
fit[i, ] <- lm(Y ~ X, data = sample)$coefficients
}
# draw density estimates
plot(density(fit[ ,2]), xlim=c(2.5, 4.5),
col = j,
main = paste("n=", n[j]),
xlab = bquote(hat(beta)[1]))
}
2.5
3.0
3.5
4.0
4.5
0.0
0.5
1.0
1.5
2.0
n= 100
β^
1
Density
2.5
3.0
3.5
4.0
4.5
0
1
2
3
n= 250
β^
1
Density
2.5
3.0
3.5
4.0
4.5
0
2
4
6
n= 1000
β^
1
Density
2.5
3.0
3.5
4.0
4.5
0
2
4
6
8
10
12
n= 3000
β^
1
Density
We find that, as n increases, the distribution of ˆβ1 concentrates around its mean, i.e., its variance
decreases. Put differently, the likelihood of observing estimates close to the true value of β1 = 3.5 grows
as we increase the sample size. The same behavior can be observed if we analyze the distribution of ˆβ0
instead.

<!-- p.97 -->
CHAPTER 4. LINEAR REGRESSION WITH ONE REGRESSOR
96
Simulation Study 3
Furthermore, (4.1) reveals that the variance of the OLS estimator for β1 decreases as the variance of
the Xi increases. In other words, as we increase the amount of information provided by the regressor,
that is, increasing V ar(X), which is used to estimate β1, we become more confident that the estimate
is close to the true value (i.e., V ar(ˆβ1) decreases). We can visualize this by reproducing Figure 4.6
from the book. To do this, we sample observations (Xi, Yi), i = 1, . . . , 100 from a bivariate normal
distribution with
E(X) = E(Y ) = 5,
V ar(X) = V ar(Y ) = 5,
and
Cov(X, Y ) = 4.
Formally, this is written down as
X
Y

i.i.d.
∼
N
5
5

,
5
4
4
5

.
(4.3)
To carry out the random sampling, we make use of the function mvrnorm() from the package MASS
(Ripley, 2023) which allows to draw random samples from multivariate normal distributions, see
?mvtnorm. Next, we use subset() to split the sample into two subsets such that the first set, set1,
consists of observations that fulfill the condition |X −X| > 1 and the second set, set2, includes the
remainder of the sample. We then plot both sets and use different colors to distinguish the observations.
# load the MASS package
library(MASS)
# set seed for reproducibility
set.seed(4)
# simulate bivariate normal data
bvndata <- mvrnorm(100,
mu = c(5, 5),
Sigma = cbind(c(5, 4), c(4, 5)))
# assign column names / convert to data.frame
colnames(bvndata) <- c("X", "Y")
bvndata <- as.data.frame(bvndata)
# subset the data
set1 <- subset(bvndata, abs(mean(X) - X) > 1)
set2 <- subset(bvndata, abs(mean(X) - X) <= 1)
# plot both data sets
plot(set1,
xlab = "X",
ylab = "Y",
pch = 19)
points(set2,

<!-- p.98 -->
CHAPTER 4. LINEAR REGRESSION WITH ONE REGRESSOR
97
col = "steelblue",
pch = 19)
legend("topleft",
legend = c("Set1",
"Set2"),
cex = 1,
pch = 19,
col = c("black","steelblue"))
2
4
6
8
10
2
4
6
8
X
Y
Set1
Set2
It is clear that observations that are close to the sample average of the Xi have less variance than those
that are farther away. Now, if we were to draw a line as accurately as possible through either of the
two sets it is intuitive that choosing the observations indicated by the black dots, i.e., using the set of
observations which has larger variance than the blue ones, would result in a more precise line. Now, let
us use OLS to estimate slope and intercept for both sets of observations. We then plot the observations
along with both regression lines.
# estimate both regression lines
lm.set1 <- lm(Y ~ X, data = set1)
lm.set2 <- lm(Y ~ X, data = set2)
# plot observations
plot(set1, xlab = "X", ylab = "Y", pch = 19)
points(set2, col = "steelblue", pch = 19)
# add both lines to the plot
abline(lm.set1, col = "black",lwd=2)
abline(lm.set2, col = "steelblue",lwd=2)
legend("bottomright",
legend = c("Set1",
"Set2"),
cex = 1,
lwd=2,
col = c("black","steelblue"))

<!-- p.99 -->
CHAPTER 4. LINEAR REGRESSION WITH ONE REGRESSOR
98
2
4
6
8
10
2
4
6
8
X
Y
Set1
Set2
Evidently, the green regression line does far better in describing data sampled from the bivariate normal
distribution stated in (4.3) than the red line. This is a nice example for demonstrating why we are
interested in a high variance of the regressor X: more variance in the Xi means more information from
which the precision of the estimation benefits.
4.6
Exercises
This interactive part of the book is only available in the HTML version.
