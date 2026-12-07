# A Review of Statistics using R > Estimation of the Population Mean

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 47-49. Cite as [ITER/011_estimation_of_the_population_mean.md p.N].

<!-- p.47 -->
Chapter 3
A Review of Statistics using R
This section reviews important statistical concepts:
• Estimation of unknown population parameters
• Hypothesis testing
• Confidence intervals
These methods are heavily used in econometrics. We will discuss them in the simple context of inference
about an unknown population mean and discuss several applications in R. These R applications rely on
the following packages which are not part of the base version of R:
• readxl - allows to import data from Excel to R.
• dplyr - provides a flexible grammar for data manipulation.
• MASS - a collection of functions for applied statistics.
Make sure these are installed before you go ahead and try to replicate the examples. The safest way to
do so is by checking whether the following code chunk executes without any errors.
library(dplyr)
library(MASS)
library(readxl)
3.1
Estimation of the Population Mean
Key Concept 3.1
Estimators and Estimates
Estimators are functions of sample data that are drawn randomly from an unknown population.
Estimates are numeric values computed by estimators based on the sample data. Estimators
are random variables because they are functions of random data. Estimates are nonrandom
numbers.
Think of some economic variable, for example hourly earnings of college graduates, denoted by Y .
Suppose we are interested in µY the mean of Y . In order to exactly calculate µY we would have to
interview every working graduate in the economy. We simply cannot do this due to time and cost
46

<!-- p.48 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
47
constraints. However, we can draw a random sample of n i.i.d. observations Y1, . . . , Yn and estimate
µY using one of the simplest estimators in the sense of Key Concept 3.1 one can think of, that is,
Y = 1
n
n
X
i=1
Yi,
the sample mean of Y . Then again, we could use an even simpler estimator for µY : the very first
observation in the sample, Y1. Is Y1 a good estimator? For now, assume that
Y ∼χ2
12,
which is not too unreasonable as hourly income is non-negative and we expect many hourly earnings to
be in a range of 5 Euro to 15 Euro. Moreover, it is common for income distributions to be skewed to
the right — a property of the χ2
12 distribution.
# plot the chi_12ˆ2 distribution
curve(dchisq(x, df=12),
from = 0,
to = 40,
ylab = "Density",
xlab = "Hourly earnings in Euro")
0
10
20
30
40
0.00
0.04
0.08
Hourly earnings in Euro
Density
We now draw a sample of n = 100 observations and take the first observation Y1 as an estimate for µY
# set seed for reproducibility
set.seed(1)
# sample from the chi_12ˆ2 distribution, use only the first observation
rsamp <- rchisq(n = 100, df = 12)
rsamp[1]
#> [1] 8.257893
The estimate 8.26 is not too far away from µY = 12 but it is somewhat intuitive that we could do
better: the estimator Y1 discards a lot of information and its variance is the population variance:
Var(Y1) = Var(Y ) = 2 · 12 = 24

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
