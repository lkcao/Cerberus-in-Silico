# Probability Theory > Random Sampling and the Distribution of Sample Averages

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 34-46. Cite as [ITER/008_random_sampling_and_the_distribution_of_sample_a.md p.N].

<!-- p.34 -->
CHAPTER 2. PROBABILITY THEORY
33
ylim = c(0, 0.8),
xlim = c(0, 10),
ylab = "Density",
main = "Density Function")
# draw the polygon
polygon(x, y, col = "orange")
0
2
4
6
8
10
0.0
0.2
0.4
0.6
0.8
Density Function
x
Density
The F distribution is related to many other distributions. An important special case encountered in
econometrics arises if the denominator degrees of freedom are large such that the FM,n distribution
can be approximated by the FM,∞distribution which turns out to be simply the distribution of a χ2
M
random variable divided by its degrees of freedom M,
W/M ∼FM,∞,
W ∼χ2
M.
2.2
Random Sampling and the Distribution of Sample Averages
To clarify the basic idea of random sampling, let us jump back to the dice rolling example:
Suppose we are rolling the dice n times. This means we are interested in the outcomes of random
Yi, i = 1, ..., n which are characterized by the same distribution. Since these outcomes are selected
randomly, they are random variables themselves and their realizations will differ each time we draw a
sample, i.e., each time we roll the dice n times. Furthermore, each observation is randomly drawn from
the same population, that is, the numbers from 1 to 6, and their individual distribution is the same.
Hence Y1, . . . , Yn are identically distributed.
Moreover, we know that the value of any of the Yi does not provide any information on the remainder
of the outcomes. In our example, rolling a six as the first observation in our sample does not alter the
distributions of Y2, . . . , Yn: all numbers are equally likely to occur. This means that all Yi are also
independently distributed. Thus Y1, . . . , Yn are independently and identically distributed (i.i.d.). The
dice example uses this most simple sampling scheme. That is why it is called simple random sampling.
This concept is summarized in Key Concept 2.5.

<!-- p.35 -->
CHAPTER 2. PROBABILITY THEORY
34
Key Concept 2.5
Simple Random Sampling and i.i.d. Random Variables
In simple random sampling, n objects are drawn at random from a population. Each object
is equally likely to end up in the sample. We denote the value of the random variable Y for
the ith randomly drawn object as Yi. Since all objects are equally likely to be drawn and
the distribution of Yi is the same for all i, the Yi, . . . , Yn are independently and identically
distributed (i.i.d.). This means the distribution of Yi is the same for all i = 1, . . . , n and Y1 is
distributed independently of Y2, . . . , Yn and Y2 is distributed independently of Y1, Y3, . . . , Yn
and so forth.
What happens if we consider functions of the sample data? Consider the example of rolling a dice
two times in a row once again. A sample now consists of two independent random draws from the set
{1, 2, 3, 4, 5, 6}. It is apparent that any function of these two random variables, e.g. their sum, is also
random. Convince yourself by executing the code below several times.
sum(sample(1:6, 2, replace = T))
#> [1] 7
Clearly, this sum, let us call it S, is a random variable as it depends on randomly drawn summands.
For this example, we can completely enumerate all outcomes and hence write down the theoretical
probability distribution of our function of the sample data S:
We face 62 = 36 possible pairs. Those pairs are
(1, 1)(1, 2)(1, 3)(1, 4)(1, 5)(1, 6)
(2, 1)(2, 2)(2, 3)(2, 4)(2, 5)(2, 6)
(3, 1)(3, 2)(3, 3)(3, 4)(3, 5)(3, 6)
(4, 1)(4, 2)(4, 3)(4, 4)(4, 5)(4, 6)
(5, 1)(5, 2)(5, 3)(5, 4)(5, 5)(5, 6)
(6, 1)(6, 2)(6, 3)(6, 4)(6, 5)(6, 6)
Thus, possible outcomes for S are
{2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12} .
Enumeration of outcomes yields

<!-- p.36 -->
CHAPTER 2. PROBABILITY THEORY
35
P(S) =











































1/36,
S = 2
2/36,
S = 3
3/36,
S = 4
4/36,
S = 5
5/36,
S = 6
6/36,
S = 7
5/36,
S = 8
4/36,
S = 9
3/36,
S = 10
2/36,
S = 11
1/36,
S = 12
(2.18)
We can also compute E(S) and Var(S) as stated in Key Concept 2.1 and Key Concept 2.2.
# Vector of outcomes
S <- 2:12
# Vector of probabilities
PS <- c(1:6, 5:1) / 36
# Expectation of S
ES <- sum(S * PS)
ES
#> [1] 7
# Variance of S
VarS <- sum((S - c(ES))ˆ2 * PS)
VarS
#> [1] 5.833333
So the distribution of S is known. It is also evident that its distribution differs considerably from the
marginal distribution, i.e, the distribution of a single dice roll’s outcome, D . Let us visualize this using
bar plots.
# divide the plotting area into one row with two columns
par(mfrow = c(1, 2),cex.main=1)
# plot the distribution of S
barplot(PS,
ylim = c(0, 0.2),
xlab = "S",
ylab = "Probability",
col = "steelblue",
space = 0,
main = "Sum of Two Dice Rolls")
# plot the distribution of D
probability <- rep(1/6, 6)
names(probability) <- 1:6

<!-- p.37 -->
CHAPTER 2. PROBABILITY THEORY
36
barplot(probability,
ylim = c(0, 0.2),
xlab = "D",
col = "steelblue",
space = 0,
main = "Outcome of a Single Dice Roll")
Sum of Two Dice Rolls
S
Probability
0.00
0.05
0.10
0.15
0.20
1
2
3
4
5
6
Outcome of a Single Dice Roll
D
0.00
0.05
0.10
0.15
0.20
Many econometric procedures deal with averages of sampled data.
It is typically assumed that
observations are drawn randomly from a larger, unknown population. As demonstrated for the sample
function S, computing an average of a random sample has the effect that the average is a random variable
itself. This random variable in turn has a probability distribution, called the sampling distribution.
Knowledge about the sampling distribution of the average is therefore crucial for understanding the
performance of econometric procedures.
The sample average of a sample of n observations Y1, . . . , Yn is
Y = 1
n
n
X
i=1
Yi = 1
n(Y1 + Y2 + · · · + Yn).
Y is also called the sample mean.
Mean and Variance of the Sample Mean
Suppose that Y1, . . . , Yn are i.i.d. and denote µY and σ2
Y as the mean and the variance of the Yi. Then
we have that
E(Y ) = E
 
1
n
n
X
i=1
Yi
!
= 1
nE
 n
X
i=1
Yi
!
= 1
n
n
X
i=1
E (Yi) = 1
n · n · µY = µY
and

<!-- p.38 -->
CHAPTER 2. PROBABILITY THEORY
37
Var(Y ) =Var
 
1
n
n
X
i=1
Yi
!
= 1
n2
n
X
i=1
Var(Yi) + 1
n2
n
X
i=1
n
X
j=1,j̸=i
cov(Yi, Yj)
=σ2
Y
n
=σ2
Y .
The second summand vanishes since cov(Yi, Yj) = 0 for i̸ = j due to independence. Consequently, the
standard deviation of the sample mean is given by
σY = σY
√n.
It is worthwhile to mention that these results hold irrespective of the underlying distribution of the Yi.
The Sampling Distribution of Y when Y Is Normally Distributed
If Y1, . . . , Yn are i.i.d. draws from a normal distribution with mean µY and variance σ2
Y , the following
holds for their sample average Y :
Y ∼N(µY , σ2
Y /n)
(2.4)
For example, if a sample Yi with i = 1, . . . , 10 is drawn from a standard normal distribution with mean
µY = 0 and variance σ2
Y = 1 we have
Y ∼N(0, 0.1).
We can use R’s random number generation facilities to verify this result. The basic idea is to simulate
outcomes of the true distribution of Y by repeatedly drawing random samples of 10 observations from
the N(0, 1) distribution and computing their respective averages. If we do this for a large number of
repetitions, the simulated data set of averages should quite accurately reflect the theoretical distribution
of Y if the theoretical result holds.
The approach sketched above is an example of what is commonly known as Monte Carlo Simulation or
Monte Carlo Experiment. To perform this simulation in R, we proceed as follows:
1. Choose a sample size n and the number of samples to be drawn, reps.
2. Use the function replicate() in conjunction with rnorm() to draw n observations from the
standard normal distribution rep times.
Note: the outcome of replicate() is a matrix with dimensions n × rep. It contains the drawn
samples as columns.
3. Compute sample means using colMeans(). This function computes the mean of each column,
i.e., of each sample and returns a vector.

<!-- p.39 -->
CHAPTER 2. PROBABILITY THEORY
38
# set sample size and number of samples
n <- 10
reps <- 10000
# perform random sampling
samples <- replicate(reps, rnorm(n)) # 10 x 10000 sample matrix
# compute sample means
sample.avgs <- colMeans(samples)
We then end up with a vector of sample averages. You can check the vector property of sample.avgs:
# check that 'sample.avgs' is a vector
is.vector(sample.avgs)
#> [1] TRUE
# print the first few entries to the console
head(sample.avgs)
#> [1] -0.1045919
0.2264301
0.5308715 -0.2243476
0.2186909
0.2564663
A straightforward approach to examine the distribution of univariate numerical data is to plot it as a
histogram and compare it to some known or assumed distribution. By default, hist() will give us a
frequency histogram, i.e., a bar chart where observations are grouped into ranges, also called bins. The
ordinate reports the number of observations falling into each of the bins. Instead, we want it to report
density estimates for comparison purposes. This is achieved by setting the argument freq = FALSE.
The number of bins is adjusted by the argument breaks.
Using curve(), we overlay the histogram with a red line, the theoretical density of a N(0, 0.1) random
variable. Remember to use the argument add = TRUE to add the curve to the current plot. Otherwise
R will open a new graphic device and discard the previous plot!1
# Plot the density histogram
hist(sample.avgs,
ylim = c(0, 1.4),
col = "steelblue" ,
freq = F,
breaks = 20,
main="Histogram of Sample Averages",
xlab="Sample Averages")
# overlay the theoretical distribution of sample averages on top of the histogram
curve(dnorm(x, sd = 1/sqrt(n)),
col = "red",
lwd = "2",
add = T)
1Hint: T and F are alternatives for TRUE and FALSE.

<!-- p.40 -->
CHAPTER 2. PROBABILITY THEORY
39
Histogram of Sample Averages
Sample Averages
Density
−1.0
−0.5
0.0
0.5
1.0
0.0
0.4
0.8
1.2
The sampling distribution of Y is indeed very close to that of a N(0, 0.1) distribution so the Monte
Carlo simulation supports the theoretical claim.
Let us discuss another example where using simple random sampling in a simulation setup helps to
verify a well known result. As discussed before, the Chi-squared distribution with M degrees of freedom
arises as the distribution of the sum of M independent squared standard normal distributed random
variables.
To visualize the claim stated in equation (2.3), we proceed similarly as in the example before:
1. Choose the degrees of freedom, DF, and the number of samples to be drawn reps.
2. Draw reps random samples of size DF from the standard normal distribution using replicate().
3. For each sample, square the outcomes and sum them up column-wise. Store the results.
Again, we produce a density estimate for the distribution underlying our simulated data using a density
histogram and overlay it with a line graph of the theoretical density function of the χ2
3 distribution.
# number of repetitions
reps <- 10000
# set degrees of freedom of a chi-Square Distribution
DF <- 3
# sample 10000 column vectors à 3 N(0,1) R.V.S
Z <- replicate(reps, rnorm(DF))
# column sums of squares
X <- colSums(Zˆ2)
# histogram of column sums of squares
hist(X,
freq = F,
col = "steelblue",
breaks = 40,
ylab = "Density",

<!-- p.41 -->
CHAPTER 2. PROBABILITY THEORY
40
main = "")
# add theoretical density
curve(dchisq(x, df = DF),
type = 'l',
lwd = 2,
col = "red",
add = T)
X
Density
0
5
10
15
20
25
0.00
0.10
0.20
Large Sample Approximations to Sampling Distributions
Sampling distributions as considered in the last section play an important role in the development of
econometric methods. There are two main approaches in characterizing sampling distributions: an
“exact” approach and an “approximate” approach.
The exact approach aims to find a general formula for the sampling distribution that holds for any
sample size n. We call this the exact distribution or finite-sample distribution. In the previous examples
of dice rolling and normal variates, we have dealt with functions of random variables whose sample
distributions are exactly known in the sense that we can write them down as analytic expressions.
However, this is not always possible. For Y , result (2.4) tells us that normality of Yi implies normality
of Y (we demonstrated this for the special case of Yi
i.i.d.
∼N(0, 1) with n = 10 using a simulation study
that involves simple random sampling). Unfortunately, the exact distribution of Y is generally unknown
and often hard to derive (or even untraceable) if we drop the assumption that the Yi have a normal
distribution.
Therefore, as it can be guessed from its name, the “approximate” approach aims to find an approximation
to the sampling distribution where it is required that the sample size n is large. A distribution that
is used as a large-sample approximation to the sampling distribution is also called the asymptotic
distribution. This is due to the fact that the asymptotic distribution is the sampling distribution
for n →∞, i.e., the approximation becomes exact if the sample size goes to infinity. However, the
difference between the sampling distribution and the asymptotic distribution is negligible for moderate
or even small sample sizes so that approximations using the asymptotic distribution are useful.
In this section we will discuss two well known results that are used to approximate sampling distributions
and thus constitute key tools in econometric theory: the law of large numbers and the central limit
theorem. The law of large numbers states that in large samples, Y is close to µY with high probability.

<!-- p.42 -->
CHAPTER 2. PROBABILITY THEORY
41
The central limit theorem says that the sampling distribution of the standardized sample average, that
is, (Y −µY )/σY is asymptotically normally distributed. It is particularly interesting that both the
results do not depend on the distribution of Y . In other words, being unable to describe the complicated
sampling distribution of Y if Y is not normal, approximations of the latter using the central limit
theorem simplify the development and applicability of econometric procedures enormously. This is a
key component underlying the theory of statistical inference for regression models. Both the results are
summarized in Key Concept 2.6 and Key Concept 2.7.
Key Concept 2.6
Convergence in Probability, Consistency and the Law of Large Numbers
The sample average Y converges in probability to µY : Y is consistent for µY if the probability
that Y is in the range (µY −ϵ) to (µY + ϵ) becomes arbitrary close to 1 as n increases for any
constant ϵ > 0. We write this as
P(µY −ϵ ≤Y ≤µY + ϵ) →1, ϵ > 0 as n →∞.
Consider the independently and identically distributed random variables Yi, i = 1, . . . , n with
expectation E(Yi) = µY and variance Var(Yi) = σ2
Y . Under the condition that σ2
Y < ∞, that is,
large outliers are unlikely, the law of large numbers states
Y
p−→µY .
The following application simulates a large number of coin tosses (you may set the number of
trials using the slider) with a fair coin and computes the fraction of heads observed for each
additional toss. The result is a random path that, as stated by the law of large numbers, shows
a tendency to approach the value of 0.5 as n grows.
This interactive application is only available in the HTML version.
The core statement of the law of large numbers is that, under quite general conditions, the probability
of obtaining a sample average Y that is close to µY is high if we have a large sample size.
Consider the example of repeatedly tossing a coin where Yi is the result of the ith coin toss. Yi is a
Bernoulli distributed random variable with p the probability of observing head
P(Yi) =
(
p,
Yi = 1
1 −p,
Yi = 0 ,
where p = 0.5 as we assume a fair coin. It is straightforward to show that
µY = p = 0.5.
Let Rn denote the proportion of heads in the first n tosses,
Rn = 1
n
n
X
i=1
Yi.
(2.5)
According to the law of large numbers, the observed proportion of heads converges in probability to
µY = 0.5, the probability of tossing head in a single coin toss,
Rn
p−→µY = 0.5 as n →∞.

<!-- p.43 -->
CHAPTER 2. PROBABILITY THEORY
42
This result is illustrated by the interactive application in Key Concept 2.6. We now show how to
replicate this using R.
The procedure is as follows:
1. Sample N observations from the Bernoulli distribution, e.g., using sample().
2. Calculate the proportion of heads Rn as in (2.5). A way to achieve this is to call cumsum() on the
vector of observations Y to obtain its cumulative sum and then divide by the respective number
of observations.
We continue by plotting the path and also add a dashed line for the benchmark probability p = 0.5.
# set seed
set.seed(1)
# set number of coin tosses and simulate
N <- 30000
Y <- sample(0:1, N, replace = T)
# Calculate R_n for 1:N
S <- cumsum(Y)
R <- S/(1:N)
# Plot the path.
plot(R,
ylim = c(0.3, 0.7),
type = "l",
col = "steelblue",
lwd = 2,
xlab = "n",
ylab = "R_n",
main = "Converging Share of Heads in Repeated Coin Tossing")
# Add a dashed line for R_n = 0.5
lines(c(0, N),
c(0.5, 0.5),
col = "darkred",
lty = 2,
lwd = 1)

<!-- p.44 -->
CHAPTER 2. PROBABILITY THEORY
43
0
5000
10000
15000
20000
25000
30000
0.3
0.4
0.5
0.6
0.7
Converging Share of Heads in Repeated Coin Tossing
n
R_n
There are several things to be said about this plot.
• The blue graph shows the observed proportion of heads when tossing a coin n times.
• Since Yi are random variables, Rn is a random variate, too. The path depicted is only one of
many possible realizations of Rn as it is determined by the 30000 observations sampled from the
Bernoulli distribution.
• If the number of coin tosses n is small, the proportion of heads may be anything but close to its
theoretical value, µY = 0.5. However, as more and more observation are included in the sample,
we find that the path stabilizes in the neighborhood of 0.5. The average of multiple trials shows a
clear tendency to converge to its expected value as the sample size increases, just as claimed by
the law of large numbers.
Key Concept 2.7
The Central Limit Theorem
Suppose that Y1, . . . , Yn are independently and identically distributed random variables with
expectation E(Yi) = µY and variance Var(Yi) = σ2
Y where 0 < σ2
Y < ∞.
The Central
Limit Theorem (CLT) states that, if the sample size n goes to infinity, the distribution of the
standardized sample average
Y −µY
σY
= Y −µY
σY /√n ,
becomes arbitrarily well approximated by the standard normal distribution.
The application below demonstrates the CLT for the sample average of normally distributed
random variables with mean 5 and variance 252. You may check the following properties:
• The distribution of the sample average is normal.
• As the sample size increases, the distribution of Y tightens around the true mean of 5.
• The distribution of the standardized sample average is close to the standard normal
distribution for large n.
This interactive application is only available in the HTML version.

<!-- p.45 -->
CHAPTER 2. PROBABILITY THEORY
44
According to the CLT, the distribution of the sample mean Y of the Bernoulli distributed random
variables Yi, i = 1, ..., n, is well approximated by the normal distribution with parameters µY = p = 0.5
and σ2
Y = p(1−p)/n = 0.25/n for large n. Consequently, for the standardized sample mean we conclude
that
Y −0.5
0.5/√n
(2.6)
should be well approximated by the standard normal distribution N(0, 1). We employ another simulation
study to demonstrate this graphically. The idea is as follows.
Draw a large number of random samples, 10000 say, of size n from the Bernoulli distribution and compute
the sample averages. Standardize the averages as shown in (2.6). Next, visualize the distribution of the
generated standardized sample averages by means of a histogram and compare to the standard normal
distribution. Repeat this for different sample sizes n to see how increasing the sample size n impacts
the simulated distribution of the averages.
In R, realize this as follows:
1. We start by defining that the next four subsequently generated figures shall be drawn in a 2 × 2
array such that they can easily be compared. This is done by calling par(mfrow = c(2, 2))
before generating the figures.
2. We define the number of repetitions reps as 10000 and create a vector of sample sizes named
sample.sizes. We consider samples of sizes 5, 20, 75, and 100.
3. Next, we combine two for() loops to simulate the data and plot the distributions. The inner
loop generates 10000 random samples, each consisting of n observations that are drawn from the
Bernoulli distribution, and computes the standardized averages. The outer loop executes the
inner loop for the different sample sizes n and produces a plot for each iteration.
# subdivide the plot panel into a 2-by-2 array
par(mfrow = c(2, 2))
# set the number of repetitions and the sample sizes
reps <- 10000
sample.sizes <- c(5, 20, 75, 100)
# set seed for reproducibility
set.seed(123)
# outer loop (loop over the sample sizes)
for (n in sample.sizes) {
samplemean <- rep(0, reps) #initialize the vector of sample means
stdsamplemean <- rep(0, reps) #initialize the vector of standardized sample means
# inner loop (loop over repetitions)
for (i in 1:reps) {
x <- rbinom(n, 1, 0.5)
samplemean[i] <- mean(x)
stdsamplemean[i] <- sqrt(n)*(mean(x) - 0.5)/0.5
}
# plot histogram and overlay the N(0,1) density in every iteration
hist(stdsamplemean,

<!-- p.46 -->
CHAPTER 2. PROBABILITY THEORY
45
col = "steelblue",
freq = FALSE,
breaks = 40,
xlim = c(-3, 3),
ylim = c(0, 0.8),
xlab = paste("n =", n),
main = "")
curve(dnorm(x),
lwd = 2,
col = "darkred",
add = TRUE)
}
n = 5
Density
−3
−2
−1
0
1
2
3
0.0
0.2
0.4
0.6
0.8
n = 20
Density
−3
−2
−1
0
1
2
3
0.0
0.2
0.4
0.6
0.8
n = 75
Density
−3
−2
−1
0
1
2
3
0.0
0.2
0.4
0.6
0.8
n = 100
Density
−3
−2
−1
0
1
2
3
0.0
0.2
0.4
0.6
0.8
We see that the simulated sampling distribution of the standardized average tends to deviate strongly
from the standard normal distribution if the sample size is small, e.g., for n = 5 and n = 10. However
as n grows, the histograms approach the standard normal distribution. The approximation works quite
well, see n = 100.
2.3
Exercises
This interactive part of the book is only available in the HTML version.
