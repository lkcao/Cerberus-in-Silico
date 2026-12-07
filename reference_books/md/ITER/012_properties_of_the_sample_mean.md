# A Review of Statistics using R > Properties of the Sample Mean

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 49-55. Cite as [ITER/012_properties_of_the_sample_mean.md p.N].

<!-- p.49 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
48
This brings us to the following question: What is a good estimator of an unknown parameter in the
first place? This question is tackled in Key Concepts 3.2 and 3.3.
Key Concept 3.2
Bias, Consistency and Efficiency
Desirable characteristics of an estimator include unbiasedness, consistency and efficiency.
Unbiasedness:
If the mean of the sampling distribution of some estimator ˆµY for the population mean µY
equals µY ,
E(ˆµY ) = µY m,
the estimator is unbiased for µY . The bias of ˆµY then is 0:
E(ˆµY ) −µY = 0.
Consistency:
We want the uncertainty of the estimator µY to decrease as the number of observations in the
sample grows. More precisely, we want the probability that the estimate ˆµY falls within a small
interval around the true value µY to get increasingly closer to 1 as n grows. We write this as
ˆµY
p−→µY .
Variance and efficiency:
We want the estimator to be efficient. Suppose we have two estimators, ˆµY and
∼µY and for
some given sample size n it holds that
E(ˆµY ) = E(
∼µY ) = µY ,
but
Var(ˆµY ) < Var(
∼µY ).
We then prefer to use ˆµY as it has a lower variance than
∼µY , meaning that ˆµY is more efficient
in using the information provided by the observations in the sample.
3.2
Properties of the Sample Mean
A more precise way to express consistency of an estimator ˆµ for a parameter µ is
P(|ˆµ −µ| < ϵ)
p
−−−−→
n→∞1
for any
ϵ > 0.
This expression says that the probability of observing a deviation from the true value µ that
is smaller than some arbitrary ϵ > 0 converges to 1 as n grows. Consistency does not require
unbiasedness.
To examine properties of the sample mean as an estimator for the corresponding population mean,
consider the following R example.
We generate a population, denoted as pop, consisting of observations Yi, where i = 1, . . . , 10000. These
observations are generated from a normal distribution with mean µ = 10 and variance σ2 = 1.
To investigate the behavior of the estimator ˆµ = ¯Y , we can draw random samples from this population

<!-- p.50 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
49
and calculate ¯Y for each of them. This is easily done by making use of the function replicate(). The
argument expr is evaluated n times. In this case we draw samples of sizes n = 5 and n = 25, compute
the sample means and repeat this exactly N = 25000 times.
For comparison purposes we store results for the estimator Y1, the first observation in a sample of size
5, separately.
# generate a fictious population
pop <- rnorm(10000, 10, 1)
# sample from the population and estimate the mean
est1 <- replicate(expr = mean(sample(x = pop, size = 5)), n = 25000)
est2 <- replicate(expr = mean(sample(x = pop, size = 25)), n = 25000)
fo <- replicate(expr = sample(x = pop, size = 5)[1], n = 25000)
Check that est1 and est2 are vectors of length 25000:
# check if object type is vector
is.vector(est1)
#> [1] TRUE
is.vector(est2)
#> [1] TRUE
# check length
length(est1)
#> [1] 25000
length(est2)
#> [1] 25000
The code chunk below produces a plot of the sampling distributions of the estimators ¯Y and Y1 on the
basis of the 25000 samples in each case. We also plot the density function of the N(10, 1) distribution.
# plot density estimate Y_1
plot(density(fo),
col = "green",
lwd = 2,
ylim = c(0, 2),
xlab = "Estimates",
main = "Sampling Distributions of Unbiased Estimators")
# add density estimate for the distribution of the sample mean with n=5 to the plot
lines(density(est1),
col = "steelblue",
lwd = 2,
bty = "l")
# add density estimate for the distribution of the sample mean with n=25 to the plot
lines(density(est2),
col = "red2",
lwd = 2)
# add a vertical line at the true parameter

<!-- p.51 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
50
abline(v = 10, lty = 2)
# add N(10,1) density to the plot
curve(dnorm(x, mean = 10),
lwd = 2,
lty = 2,
add = T)
# add a legend
legend("topleft",
legend = c("N(10,1)",
expression(Y[n == 1]),
expression(bar(Y)[n == 5]),
expression(bar(Y)[n == 25])
),
lty = c(2, 1, 1, 1),
col = c("black","green", "steelblue", "red2"),
lwd = 2)
6
8
10
12
14
0.0
0.5
1.0
1.5
2.0
Sampling Distributions of Unbiased Estimators
Estimates
Density
N(10,1)
Yn=1
Yn=5
Yn=25
First, all sampling distributions (represented by the solid lines) are centered around µ = 10. This is
evidence for the unbiasedness of Y1, Y 5 and Y 25. Of course, the theoretical density N(10, 1) is also
centered at 10.
Next, have a look at the spread of the sampling distributions. Several things are noteworthy:
• The sampling distribution of Y1 (green curve) tracks the density of the N(10, 1) distribution (black
dashed line) pretty closely. In fact, the sampling distribution of Y1 is the N(10, 1) distribution.
This is less surprising if you keep in mind that the Y1 estimator does nothing but reporting
an observation that is randomly selected from a population with N(10, 1) distribution. Hence,
Y1 ∼N(10, 1). Note that this result does not depend on the sample size n: the sampling
distribution of Y1 is always the population distribution, no matter how large the sample is, Y1 is
a good estimate of µY , but we can do better.
• Both the sampling distributions of Y show less dispersion than the sampling distribution of Y1.

<!-- p.52 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
51
This means that Y has a lower variance than Y1. In view of Key Concepts 3.2 and 3.3, we find
that Y is a more efficient estimator than Y1. In fact, this holds for all n > 1.
• Y shows a behavior illustrating consistency (see Key Concept 3.2). The blue and the red densities
are much more concentrated around µ = 10 than the green one. As the number of observations is
increased from 1 to 5, the sampling distribution tightens around the true parameter. By increasing
the sample size to 25, this effect becomes more apparent. This implies that the probability of
obtaining estimates that are close to the true value increases with n. This is also reflected by the
estimated values of the density function close to 10: the larger the sample size, the larger the
value of the density.
We encourage you to go ahead and modify the code. Try out different values for the sample size and
see how the sampling distribution of Y changes!
Y is the Least Squares Estimator of µY
Assume you have some observations Y1, . . . , Yn on Y ∼N(10, 1) (which is unknown) and would like
to find an estimator m that predicts the observations as good as possible. Here, we aim to find an
estimator m that results in a small total squared deviation between the predicted and observed values.
Mathematically, this means we want to find an m that minimizes
n
X
i=1
(Yi −m)2.
(3.1)
Think of Yi −m as the mistake made when predicting Yi by m. We could also minimize the sum of
absolute deviations from m but minimizing the sum of squared deviations is mathematically more
convenient (and will lead to a different result). That is why the estimator we are looking for is called
the least squares estimator. m = Y , the sample mean, is this estimator.
We can show this by generating a random sample and plotting (3.1) as a function of m.
# define the function and vectorize it
sqm <- function(m) {
sum((y-m)ˆ2)
}
sqm <- Vectorize(sqm)
# draw random sample and compute the mean
y <- rnorm(100, 10, 1)
mean(y)
#> [1] 10.1364
# plot the objective function
curve(sqm(x),
from = -50,
to = 70,
xlab = "m",
ylab = "sqm(m)")
# add vertical line at mean(y)
abline(v = mean(y),
lty = 2,
col = "darkred")

<!-- p.53 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
52
# add annotation at mean(y)
text(x = mean(y),
y = 0,
labels = paste(round(mean(y), 2)))
−40
−20
0
20
40
60
0e+00
2e+05
m
sqm(m)
10.14
Notice that (3.1) is a quadratic function so that there is only one minimum. The plot shows that this
minimum lies exactly at the sample mean of the sample data.
Some R functions can only interact with functions that take a vector as an input and evaluate
the function body on every entry of the vector, for example curve(). We call such functions
vectorized functions and it is often a good idea to write vectorized functions yourself, although
this is cumbersome in some cases. Having a vectorized function in R is never a drawback
since, these functions work on both single values and vectors.
Let us look at the function sqm(), which is non-vectorized:
sqm <- function(m) {
sum((y-m)ˆ2) #body of the function
}
Providing, e.g., c(1,2,3) as the argument m would cause an error since then the operation
y-m is invalid: the vectors y and m are of incompatible dimensions. This is why we cannot
use sqm() in conjunction with curve().
Here Vectorize() comes into play. It generates a vectorized version of a non-vectorized
function.
Why is Random Sampling Important ?
So far, we assumed (sometimes implicitly) that the observed data Y1, . . . , Yn are the result of a sampling
process that satisfies the assumption of simple random sampling. This assumption often is fulfilled
when estimating a population mean using Y . If this is not the case, estimates may be biased.
Let us fall back to pop, the fictitious population of 10000 observations and compute the population
mean µpop:
# compute the population mean of pop
mean(pop)
#> [1] 9.992604

<!-- p.54 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
53
Next we sample 25 observations from pop with sample() and estimate µpop using Y repeatedly. However,
now we use a sampling scheme that deviates from simple random sampling: instead of ensuring that each
member of the population has the same chance to end up in a sample, we assign a higher probability of
being sampled to the 2500 smallest observations of the population by setting the argument prob to a
suitable vector of probability weights:
# simulate outcomes for the sample mean when the i.i.d. assumption fails
est3 <-
replicate(n = 25000,
expr = mean(sample(x = sort(pop),
size = 25,
prob = c(rep(4, 2500), rep(1, 7500)))))
# compute the sample mean of the outcomes
mean(est3)
#> [1] 9.443067
Next we plot the sampling distribution of Y for this non-i.i.d. case and compare it to the sampling
distribution when the i.i.d. assumption holds.
# sampling distribution of sample mean, i.i.d. holds, n=25
plot(density(est2),
col = "steelblue",
lwd = 2,
xlim = c(8, 11),
xlab = "Estimates",
main = "When the i.i.d. Assumption Fails")
# sampling distribution of sample mean, i.i.d. fails, n=25
lines(density(est3),
col = "red2",
lwd = 2)
# add a legend
legend("topleft",
legend = c(expression(bar(Y)[n == 25]~", i.i.d. fails"),
expression(bar(Y)[n == 25]~", i.i.d. holds")
),
lty = c(1, 1),
col = c("red2", "steelblue"),
lwd = 2)

<!-- p.55 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
54
8.0
8.5
9.0
9.5
10.0
10.5
11.0
0.0
0.5
1.0
1.5
2.0
When the i.i.d. Assumption Fails
Estimates
Density
Yn=25 , i.i.d. fails
Yn=25 , i.i.d. holds
Here, the failure of the i.i.d. assumption implies that, on average, we underestimate µY using Y : the
corresponding distribution of Y is shifted to the left. In other words, Y is a biased estimator for µY if
the i.i.d. assumption does not hold.
3.3
Hypothesis Tests concerning the Population Mean
In this section we briefly review concepts in hypothesis testing and discuss how to conduct hypothesis
tests in R. We focus on drawing inferences about an unknown population mean.
About Hypotheses and Hypothesis Testing
In a significance test we want to exploit the information contained in a sample as evidence in favor of
against a hypothesis. Essentially, hypotheses are simple questions that can be answered by ‘yes’ or ‘no’.
In a hypothesis test we typically deal with two different hypotheses:
• The null hypothesis, denoted by H0, is the hypothesis we are interested in testing.
• There must be an alternative hypothesis, denoted by H1, the hypothesis that is thought to hold if
the null hypothesis is rejected.
The null hypothesis that the population mean of Y equals the value µY,0 is written as
H0 : E(Y ) = µY,0.
Often the alternative hypothesis is chosen such that it is the most general one,
H1 : E(Y )̸ = µY,0,
meaning that E(Y ) may be anything but the value under the null hypothesis. This is called a two-sided
alternative.
For the sake of brevity, we only consider two-sided alternatives in the subsequent sections of this
chapter.
