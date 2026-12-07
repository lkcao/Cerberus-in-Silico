# Probability Theory > Random Variables and Probability Distributions (part 1/2)

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 15-24. Cite as [ITER/006_random_variables_and_probability_distributions_p.md p.N].

<!-- p.15 -->
Chapter 2
Probability Theory
This chapter reviews some basic concepts of probability theory and demonstrates how they can be
applied in R.
Most of the statistical functionalities in base R are collected in the stats package. It provides simple
functions which compute descriptive measures and facilitate computations involving a variety of
probability distributions. It also contains more sophisticated routines that, enable the user to estimate
a large number of models based on the same data or help to conduct extensive simulation studies.
stats is part of the base distribution of R, meaning that it is installed by default, so there is no need to
run install.packages("stats") or library("stats"). Simply execute library(help = "stats")
in the console to view the documentation and a complete list of all functions gathered in stats. For
most packages a documentation that can be viewed within RStudio is available. Documentation can be
invoked using the ? operator, for example, upon execution of ?stats the documentation of the stats
package is shown in the help tab of the bottom-right pane.
Subsequently, our focus is on (some of) the probability distributions handled by R and how to use the
relevant functions to solve simple problems. Afterwards, we will review some core concepts of probability
theory. Among other things, you will learn how to draw random numbers, how to compute densities,
probabilities, quantiles and alike. As we shall see, it is very convenient to do these computations in R.
2.1
Random Variables and Probability Distributions
Let us briefly review some basic concepts of probability theory.
• The mutually exclusive results of a random process are called the outcomes. ‘Mutually exclusive’
means that only one of the possible outcomes can be observed.
• We refer to the probability of an outcome as the proportion that the outcome occurs in the long
run, that is, if the experiment is repeated many times.
• The set of all possible outcomes of a random variable is called the sample space.
• An event is a subset of the sample space and consists of one or more outcomes.
These ideas are unified in the concept of a random variable which is a numerical summary of random
outcomes. Random variables can be discrete or continuous.
• Discrete random variables have discrete outcomes, e.g., 0 and 1.
• A continuous random variable may take on a continuum of possible values.
14

<!-- p.16 -->
CHAPTER 2. PROBABILITY THEORY
15
Table 2.1: PDF and CDF of a Dice Roll
Outcome
1
2
3
4
5
6
Probability
1/6
1/6
1/6
1/6
1/6
1/6
Cumulative Probability
1/6
2/6
3/6
4/6
5/6
1
Probability Distributions of Discrete Random Variables
A typical example for a discrete random variable D is the result of a dice roll: in terms of a random
experiment this is nothing but randomly selecting a sample of size 1 from a set of numbers which
are mutually exclusive outcomes. Here, the sample space is {1, 2, 3, 4, 5, 6} and we can think of many
different events, e.g., ‘the observed outcome lies between 2 and 5’.
A basic function to draw random samples from a specified set of elements is the function sample(), see
?sample. We can use it to simulate the random outcome of a dice roll. Let’s roll the dice!
sample(1:6, size=1)
#> [1] 5
The probability distribution of a discrete random variable is the list of all possible values of the variable
and their probabilities that sum to 1. The cumulative probability distribution function gives the
probability that the random variable is less than or equal to a particular value.
For the dice roll, the probability distribution and the cumulative probability distribution are summarized
in Table 2.1.
We can easily plot both functions using R. Since the probability is equal to 1/6 for each outcome, we
can set up the probability vector using the function rep(), which replicates a given value a specified
number of times.
# generate the vector of probabilities
probability <- rep(1/6, 6)
# plot the probabilities
plot(probability,
xlab = "Outcomes",
ylab="Probability",
main = "Probability Distribution",
pch=20)

<!-- p.17 -->
CHAPTER 2. PROBABILITY THEORY
16
1
2
3
4
5
6
0.10
0.14
0.18
0.22
Probability Distribution
Outcomes
Probability
For the cumulative probability distribution we need the cumulative probabilities, i.e., we need the
cumulative sums of the vector probability. These sums can be computed using cumsum().
# generate the vector of cumulative probabilities
cum_probability <- cumsum(probability)
# plot the probabilites
plot(cum_probability,
xlab = "Outcomes",
ylab="Cumulative Probability",
main = "Cumulative Probability Distribution",
pch=20)
1
2
3
4
5
6
0.2
0.4
0.6
0.8
1.0
Cumulative Probability Distribution
Outcomes
Cumulative Probability

<!-- p.18 -->
CHAPTER 2. PROBABILITY THEORY
17
Bernoulli Trials
The set of elements from which sample() draws outcomes does not have to consist of numbers only.
We might as well simulate coin tossing with outcomes H (heads) and T (tails).
sample(c("H", "T"), 1)
#> [1] "H"
The result of a single coin toss is a Bernoulli distributed random variable, i.e., a variable with two
possible distinct outcomes.
Imagine you are about to toss a coin 10 times in a row and wonder how likely it is to end up with a 5
times heads. This is a typical example of what we call a Bernoulli experiment as it consists of n = 10
Bernoulli trials that are independent of each other and we are interested in the likelihood of observing
k = 5 successes (H) that occur with probability p = 0.5 (assuming a fair coin) in each trial. Note that
the order of the outcomes does not matter here.
It is a well known result that the number of successes k in a Bernoulli experiment follows a binomial
distribution. We denote this as
k ∼B(n, p).
The probability of observing k successes in the experiment B(n, p) is given by
f(k) = P(k) =
n
k

· pk · (1 −p)n−k =
n!
k!(n −k)! · pk · (1 −p)n−k,
as
n
k

the binomial coefficient.
In R, we can solve problems like the one stated above by means of the function dbinom() which
calculates P(k|n, p) the probability of the binomial distribution given the parameters x (k), size (n),
and prob (p), see ?dbinom. Let us compute P(k = 5|n = 10, p = 0.5) (we write this as P(k = 5)).
dbinom(x = 5,
size = 10,
prob = 0.5)
#> [1] 0.2460938
We conclude that P(k = 5), the probability of observing Head k = 5 times when tossing a fair coin
n = 10 times is about 24.6%.
Now assume we are interested in P(4 ≤k ≤7), i.e., the probability of observing 4, 5, 6 or 7 successes
for B(10, 0.5). This may be computed by providing a vector as the argument x in our call of dbinom()
and summing up using sum().
# compute P(4 <= k <= 7) using 'dbinom()'
sum(dbinom(x = 4:7, size = 10, prob = 0.5))
#> [1] 0.7734375
An alternative approach is to use pbinom(), the distribution function of the binomial distribution to
compute
P(4 ≤k ≤7) = P(k ≤7) −P(k ≤3).

<!-- p.19 -->
CHAPTER 2. PROBABILITY THEORY
18
# compute P(4 <= k <= 7) using 'pbinom()'
pbinom(size = 10, prob = 0.5, q = 7) - pbinom(size = 10, prob = 0.5, q = 3)
#> [1] 0.7734375
The probability distribution of a discrete random variable is nothing but a list of all possible outcomes
that can occur and their respective probabilities. In the coin tossing example, we have 11 possible
outcomes for k.
# set up vector of possible outcomes
k <- 0:10
k
#>
[1]
0
1
2
3
4
5
6
7
8
9 10
To visualize the probability distribution function of k we may therefore do the following:
# assign the probabilities
probability <- dbinom(x = k,
size = 10,
prob = 0.5)
# plot the outcomes against their probabilities
plot(x = k,
y = probability,
ylab="Probability",
main = "Probability Distribution Function",
pch=20)
0
2
4
6
8
10
0.00
0.10
0.20
Probability Distribution Function
k
Probability
In a similar fashion we may plot the cumulative distribution function of k by executing the following
code chunk:
# compute cumulative probabilities
prob <- pbinom(q = k,
size = 10,
prob = 0.5)

<!-- p.20 -->
CHAPTER 2. PROBABILITY THEORY
19
# plot the cumulative probabilities
plot(x = k,
y = prob,
ylab="Probability",
main = "Cumulative Distribution Function",
pch=20)
0
2
4
6
8
10
0.0
0.4
0.8
Cumulative Distribution Function
k
Probability
Expected Value, Mean and Variance
The expected value of a random variable is, loosely, the long-run average value of its outcomes when
the number of repeated trials is large. For a discrete random variable, the expected value is computed
as a weighted average of its possible outcomes whereby the weights are the related probabilities. This
is formalized in Key Concept 2.1.
Key Concept 2.1
Expected Value and the Mean
Suppose the random variable Y takes on k possible values, y1, . . . , yk, where y1 denotes the first
value, y2 denotes the second value, and so forth, and that the probability that Y takes on y1
is p1, the probability that Y takes on y2 is p2 and so forth. The expected value of Y , E(Y ) is
defined as
E(Y ) = y1p1 + y2p2 + · · · + ykpk =
k
X
i=1
yipi,
where the notation Pk
i=1 yipi means ¨the sum of yi pi for i running from 1 to k¨. The expected
value of Y is also called the mean of Y or the expectation of Y and is denoted by µY .
In the dice example, the random variable, D say, takes on 6 possible values d1 = 1, d2 = 2, . . . , d6 = 6.
Assuming a fair die, each of the 6 outcomes occurs with a probability of 1/6. It is therefore easy to
calculate the exact value of E(D) by hand:

<!-- p.21 -->
CHAPTER 2. PROBABILITY THEORY
20
E(D) = 1
6
6
X
i=1
di = 3.5.
E(D) is simply the average of the natural numbers from 1 to 6 since all weights pi are 1/6. This can be
easily calculated using the function mean() which computes the arithmetic mean of a numeric vector.
# compute mean of natural numbers from 1 to 6
mean(1:6)
#> [1] 3.5
An example of sampling with replacement is rolling a dice three times in a row.
# set seed for reproducibility
set.seed(1)
# rolling a dice three times in a row
sample(1:6, 3, replace = T)
#> [1] 1 4 1
Note that every call of sample(1:6, 3, replace = T) gives a different outcome since we draw with
replacement at random. To allow you to reproduce the results of computations that involve random
numbers, we will use set.seed() to set R’s random number generator to a specific state. You should
check that it actually works: set the seed in your R session to 1 and verify that you obtain the same
three random numbers!
Sequences of random numbers generated by R are pseudo-random numbers, i.e., they are
not “truly” random but approximate the properties of sequences of random numbers. Since
this approximation is good enough for our purposes we refer to pseudo-random numbers as
random numbers throughout this book.
In general, sequences of random numbers are generated by functions called “pseudo-random
number generators” (PRNGs). The PRNG in R works by performing some operation on a
deterministic value. Generally, this value is the previous number generated by the PRNG.
However, the first time the PRNG is used, there is no previous value. A “seed” is the first
value of a sequence of numbers — it initializes the sequence. Each seed value will correspond
to a different sequence of values. In R a seed can be set using set.seed().
This is convenient for us:
If we provide the same seed twice, we get the same sequence of numbers twice. Thus,
setting a seed before executing R code which involves random numbers makes the outcome
reproducible!
Of course, we could also consider a much bigger number of trials, let’s say 10000. By doing so, it would
be pointless to simply print the results to the console since, by default, R displays up to 1000 entries of
large vectors and omits the remainder (give it a try). Eyeballing the numbers does not reveal much.
Instead, let us calculate the sample average of the outcomes using mean() and see if the result comes
close to the expected value E(D) = 3.5.
# set seed for reproducibility
set.seed(1)
# compute the sample mean of 10000 dice rolls
mean(sample(1:6,
10000,

<!-- p.22 -->
CHAPTER 2. PROBABILITY THEORY
21
replace = T))
#> [1] 3.5138
We find the sample mean to be fairly close to the expected value. This result will be discussed in
Chapter 2.2 in more detail.
Other frequently encountered measures are the variance and the standard deviation. Both are measures
of the dispersion of a random variable.
Key Concept 2.2
Variance and Standard Deviation
The variance of the discrete random variable Y , denoted by σ2
Y , is
σ2
Y = Var(Y ) = E

(Y −µY )2
=
k
X
i=1
(yi −µY )2pi.
The standard deviation of Y is σY , the square root of the variance. The units of the standard
deviation are the same as the units of Y .
The variance as defined in Key Concept 2.2, being a population quantity, is not implemented as a
function in R. Instead we have the function var() which computes the sample variance
s2
Y =
1
n −1
n
X
i=1
(yi −y)2.
Remember that s2
Y is different from the so called population variance of a discrete random variable Y ,
Var(Y ) = 1
N
N
X
i=1
(yi −µY )2.
since it measures how the n observations in the sample are dispersed around the sample average y.
Instead, Var(Y ) measures the dispersion of the whole population (N members) around the population
mean µY . The difference becomes clear when we look at our dice rolling example. For D we have
Var(D) = 1
6
6
X
i=1
(di −3.5)2 = 2.92
which is obviously different from the result of s2 as computed by var().
var(1:6)
#> [1] 3.5
The sample variance as computed by var() is an estimator of the population variance. You may check
this using the widget below.
Probability Distributions of Continuous Random Variables
Since a continuous random variable takes on a continuum of possible values, we cannot use the concept
of a probability distribution as used for discrete random variables. Instead, the probability distribution
of a continuous random variable is summarized by its probability density function (PDF).

<!-- p.23 -->
CHAPTER 2. PROBABILITY THEORY
22
The cumulative probability distribution function (CDF) for a continuous random variable is defined
just as in the discrete case. Hence, the CDF of a continuous random variables states the probability
that the random variable is less than or equal to a particular value.
For completeness, we present revisions of Key Concepts 2.1 and 2.2 for the continuous case.
Key Concept 2.3
Probabilities, Expected Value and Variance of a Continuous Random Variable
Let fY (y) denote the probability density function of Y . The probability that Y falls between a
and b where a < b is
P(a ≤Y ≤b) =
Z b
a
fY (y)dy.
We further have that P(−∞≤Y ≤∞) = 1 and therefore
R ∞
−∞fY (y)dy = 1.
As for the discrete case, the expected value of Y is the probability weighted average of its values.
Due to continuity, we use integrals instead of sums. The expected value of Y is defined as
E(Y ) = µY =
Z
yfY (y)dy.
The variance is the expected value of (Y −µY )2. We thus have
Var(Y ) = σ2
Y =
Z
(y −µY )2fY (y)dy.
Let us discuss an example:
Consider the continuous random variable X with PDF
fX(x) = 3
x4 , x > 1.
• We can show analytically that the integral of fX(x) over the real line equals 1.
Z
fX(x)dx =
Z ∞
1
3
x4 dx
(2.1)
= lim
t→∞
Z t
1
3
x4 dx
(2.2)
= lim
t→∞−x−3|t
x=1
(2.3)
= −

lim
t→∞
1
t3 −1

(2.4)
=1
(2.5)
• The expectation of X can be computed as follows:

<!-- p.24 -->
CHAPTER 2. PROBABILITY THEORY
23
E(X) =
Z
x · fX(x)dx =
Z ∞
1
x · 3
x4 dx
(2.6)
= −3
2x−2|∞
x=1
(2.7)
= −3
2

lim
t→∞
1
t2 −1

(2.8)
=3
2
(2.9)
• Note that the variance of X can be expressed as Var(X) = E(X2) −E(X)2. Since E(X) has
been computed in the previous step, we seek E(X2):
E(X2) =
Z
x2 · fX(x)dx =
Z ∞
1
x2 · 3
x4 dx
(2.10)
= −3x−1|∞
x=1
(2.11)
= −3

lim
t→∞
1
t −1

(2.12)
=3
(2.13)
So we have shown that the area under the curve equals one, that the expectation is E(X) = 3
2 and
we found the variance to be Var(X) = 3
4. However, this was tedious and, as we shall see, an analytic
approach is not applicable for some PDFs, e.g., if integrals have no closed form solutions.
Luckily, R also enables us to easily find the results derived above. The tool we use for this is the
function integrate(). First, we have to define the functions we want to calculate integrals for as R
functions, i.e., the PDF fX(x) as well as the expressions x · fX(x) and x2 · fX(x).
# define functions
f <- function(x) 3 / xˆ4
g <- function(x) x * f(x)
h <- function(x) xˆ2 * f(x)
Next, we use integrate() and set lower and upper limits of integration to 1 and ∞using arguments
lower and upper. By default, integrate() prints the result along with an estimate of the approximation
error to the console. However, the outcome is not a numeric value one can readily do further calculation
with. In order to get only a numeric value of the integral, we need to use the $ operator in conjunction
with the value. The $ operator is used to extract elements by name from an object of type list.
# compute area under the density curve
area <- integrate(f,
lower = 1,
upper = Inf)$value
area
#> [1] 1
# compute E(X)
EX <- integrate(g,
lower = 1,
upper = Inf)$value
EX
