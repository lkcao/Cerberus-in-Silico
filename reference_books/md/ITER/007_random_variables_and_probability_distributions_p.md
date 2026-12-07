# Probability Theory > Random Variables and Probability Distributions (part 2/2)

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 25-34. Cite as [ITER/007_random_variables_and_probability_distributions_p.md p.N].

<!-- p.25 -->
CHAPTER 2. PROBABILITY THEORY
24
#> [1] 1.5
# compute Var(X)
VarX <- integrate(h,
lower = 1,
upper = Inf)$value - EXˆ2
VarX
#> [1] 0.75
Although there is a wide variety of distributions, the ones most often encountered in econometrics are
the normal, chi-squared, Student t and F distributions. Therefore we will discuss some core R functions
that allow us to do calculations involving densities, probabilities and quantiles of these distributions.
Every probability distribution that R handles has four basic functions whose names consist of a prefix
followed by a root name. As an example, take the normal distribution. The root name of all four
functions associated with the normal distribution is norm. The four prefixes are
• d for “density” - probability function / probability density function
• p for “probability” - cumulative distribution function
• q for “quantile” - quantile function (inverse cumulative distribution function)
• r for “random” - random number generator
Thus, for the normal distribution we have the R functions dnorm(), pnorm(), qnorm() and rnorm().
The Normal Distribution
Perhaps the most important probability distribution considered here is the normal distribution. This is
not least due to the special role of the standard normal distribution and the Central Limit Theorem which
is to be treated shortly. Normal distributions are symmetric and bell-shaped. A normal distribution is
characterized by its mean µ and its standard deviation σ, concisely expressed by N(µ, σ2). The normal
distribution has the PDF
f(x) =
1
√
2πσ exp −(x −µ)2/(2σ2).
(2.14)
For the standard normal distribution we have µ = 0 and σ = 1. Standard normal variates are often
denoted by Z. Usually, the standard normal PDF is denoted by ϕ and the standard normal CDF is
denoted by Φ. Hence,
ϕ(c) = Φ′(c) ,
Φ(c) = P(Z ≤c) ,
Z ∼N(0, 1).
Note that the notation X ∼Y reads as “X is distributed as Y”. In R, we can conveniently obtain
densities of normal distributions using the function dnorm(). Let us draw a plot of the standard normal
density function using curve() together with dnorm().
# draw a plot of the N(0,1) PDF
curve(dnorm(x),
xlim = c(-3.5, 3.5),
ylab = "Density",
main = "Standard Normal Density Function")

<!-- p.26 -->
CHAPTER 2. PROBABILITY THEORY
25
−3
−2
−1
0
1
2
3
0.0
0.1
0.2
0.3
0.4
Standard Normal Density Function
x
Density
We can obtain the density at different positions by passing a vector to dnorm().
# compute density at x=-1.96, x=0 and x=1.96
dnorm(x = c(-1.96, 0, 1.96))
#> [1] 0.05844094 0.39894228 0.05844094
Similar to the PDF, we can plot the standard normal CDF using curve(). We can use dnorm() for
this but it is much more convenient to rely on pnorm().
# plot the standard normal CDF
curve(pnorm(x),
xlim = c(-3.5, 3.5),
ylab = "Probability",
main = "Standard Normal Cumulative Distribution Function")
−3
−2
−1
0
1
2
3
0.0
0.4
0.8
Standard Normal Cumulative Distribution Function
x
Probability
We can also use R to calculate the probability of events associated with a standard normal variate.

<!-- p.27 -->
CHAPTER 2. PROBABILITY THEORY
26
Let us say we are interested in P(Z ≤1.337). For some continuous random variable Z on [−∞, ∞]
with density g(x) we would have to determine G(x), the anti-derivative of g(x) so that
P(Z ≤1.337) = G(1.337) =
Z 1.337
−∞
g(x)dx.
If Z ∼N(0, 1), we have g(x) = ϕ(x). There is no analytic solution to the integral above. Fortunately,
R offers good approximations. The first approach makes use of the function integrate() which allows
to solve one-dimensional integration problems using a numerical method. For this, we first define the
function we want to compute the integral of as an R function f. In our example, f is the standard
normal density function and hence takes a single argument x. Following the definition of ϕ(x) we define
f as
# define the standard normal PDF as an R function
f <- function(x) {
1/(sqrt(2 * pi)) * exp(-0.5 * xˆ2)
}
Let us check if this function computes standard normal densities by passing a vector.
# define a vector of reals
quants <- c(-1.96, 0, 1.96)
# compute densities
f(quants)
#> [1] 0.05844094 0.39894228 0.05844094
# compare to the results produced by 'dnorm()'
f(quants) == dnorm(quants)
#> [1] TRUE TRUE TRUE
The results produced by f() are indeed equivalent to those given by dnorm().
Next, we call integrate() on f() and specify the arguments lower and upper, the lower and upper
limits of integration.
# integrate f()
integrate(f,
lower = -Inf,
upper = 1.337)
#> 0.9093887 with absolute error < 1.7e-07
We find that the probability of observing Z ≤1.337 is about 90.94%.
A second and much more convenient way is to use the function pnorm(), the standard normal cumulative
distribution function.
# compute the probability using pnorm()
pnorm(1.337)
#> [1] 0.9093887
The result matches the outcome of the approach using integrate().
Let us discuss some further examples:
A commonly known result is that 95% probability mass of a standard normal distribution lies in the
interval [−1.96, 1.96], that is, in a distance of about 2 standard deviations to the mean. We can easily

<!-- p.28 -->
CHAPTER 2. PROBABILITY THEORY
27
confirm this by calculating
P(−1.96 ≤Z ≤1.96) = 1 −2 × P(Z ≤−1.96),
due to symmetry of the standard normal PDF. Thanks to R, we can abandon the table of the standard
normal CDF found in many other textbooks and instead solve this fast by using pnorm().
# compute the probability
1 - 2 * (pnorm(-1.96))
#> [1] 0.9500042
To make statements about the probability of observing outcomes of Y in some specific range it is more
convenient when we standardize first as shown in Key Concept 2.4.
Key Concept 2.4
Computing Probabilities Involving Normal Random Variables
Suppose Y is normally distributed with mean µ and variance σ2:
Y ∼N(µ, σ2)
Then Y is standardized by subtracting it from its mean and then dividing it by its standard
deviation:
Z = Y −µ
σ
.
Let c1 and c2 denote two numbers whereby c1 < c2 and further d1 = (c1 −µ)/σ and d2 =
(c2 −µ)/σ. Then
P(Y ≤c2) = P(Z ≤d2) = Φ(d2),
P(Y ≥c1) = P(Z ≥d1) = 1 −Φ(d1),
P(c1 ≤Y ≤c2) = P(d1 ≤Z ≤d2) = Φ(d2) −Φ(d1).
Now consider a random variable Y with Y ∼N(5, 25). R functions that handle the normal distribution
can perform the standardization. If we are interested in P(3 ≤Y ≤4) we can use pnorm() and
adjust for a mean and/or a standard deviation that deviate from µ = 0 and σ = 1 by specifying the
arguments mean and sd accordingly. Attention: the argument sd requires the standard deviation, not
the variance!
pnorm(4, mean = 5, sd = 5) - pnorm(3, mean = 5, sd = 5)
#> [1] 0.07616203
An extension of the normal distribution in a univariate setting is the multivariate normal distribution.
The joint PDF of two random normal variables X and Y is given by
gX,Y (x, y) =
1
2πσXσY
p
1 −ρ2
XY
· exp
(
1
−2(1 −ρ2
XY )
"x −µx
σX
2
−2ρXY
x −µX
σX
 y −µY
σY

+
y −µY
σY
2#)
.
(2.15)
Equation (2.15) contains the bivariate normal PDF. It is somewhat hard to gain insights from this
complicated expression. Instead, let us consider the special case where X and Y are uncorrelated

<!-- p.29 -->
CHAPTER 2. PROBABILITY THEORY
28
standard normal random variables with densities fX(x) and fY (y) with joint normal distribution. We
then have the parameters σX = σY = 1, µX = µY = 0 (due to marginal standard normality) and
ρXY = 0 (due to independence). The joint density of X and Y then becomes
gX,Y (x, y) = fX(x)fY (y) = 1
2π · exp

−1
2

x2 + y2
,
(2.2)
the PDF of the bivariate standard normal distribution. The widget below provides an interactive
three-dimensional plot of (2.2).
This interactive part of the book is only available in the HTML version.
By moving the cursor over the plot you can see that the density is rotationally invariant, i.e., the
density at (a, b) solely depends on the distance of (a, b) to the origin: geometrically, regions of equal
density are edges of concentric circles in the XY-plane, centered at (µX = 0, µY = 0).
The normal distribution has some remarkable characteristics. For example, for two jointly normally
distributed variables X and Y , the conditional expectation function is linear: one can show that
E(Y |X) = E(Y ) + ρ σY
σX
(X −E(X)).
The interactive widget below shows standard bivariate normally distributed sample data along with
the conditional expectation function E(Y |X) and the marginal densities of X and Y . All elements
adjust accordingly as you vary the parameters.
This interactive part of the book is only available in the HTML version.
The Chi-Squared Distribution
The chi-squared distribution is another distribution relevant in econometrics. It is often needed when
testing special types of hypotheses frequently encountered when dealing with regression models.
The sum of M squared independent standard normal distributed random variables follows a chi-squared
distribution with M degrees of freedom:
Z2
1 + · · · + Z2
M =
M
X
m=1
Z2
m ∼χ2
M with Zm
i.i.d.
∼N(0, 1).
A χ2 distributed random variable with M degrees of freedom has expectation M, mode at M −2 for
M ≥2 and variance 2 · M. For example, for
Z1, Z2, Z3
i.i.d.
∼N(0, 1),
it holds that
Z2
1 + Z2
2 + Z2
3 ∼χ2
3.
(2.3)
Using the code below, we can display the PDF and the CDF of a χ2
3 random variable in a single plot.
This is achieved by setting the argument add = TRUE in the second call of curve(). Further we adjust
limits of both axes using xlim and ylim and choose different colors to make both functions better
distinguishable. The plot is completed by adding a legend with help of legend().

<!-- p.30 -->
CHAPTER 2. PROBABILITY THEORY
29
# plot the PDF
curve(dchisq(x, df = 3),
xlim = c(0, 10),
ylim = c(0, 1),
col = "blue",
ylab = "",
main = "p.d.f. and c.d.f of Chi-Squared Distribution, M = 3")
# add the CDF to the plot
curve(pchisq(x, df = 3),
xlim = c(0, 10),
add = TRUE,
col = "red")
# add a legend to the plot
legend("topleft",
c("PDF", "CDF"),
col = c("blue", "red"),
lty = c(1, 1))
0
2
4
6
8
10
0.0
0.4
0.8
p.d.f. and c.d.f of Chi−Squared Distribution, M = 3
x
PDF
CDF
Since the outcomes of a χ2
M distributed random variable are always positive, the support of the related
PDF and CDF is R≥0.
As expectation and variance depend (solely!) on the degrees of freedom, the distribution’s shape changes
drastically if we vary the number of squared standard normals that are summed up. This relation is
often depicted by overlaying densities for different M, see the Wikipedia Article.
We reproduce this here by plotting the density of the χ2
1 distribution on the interval [0, 15] with curve().
In the next step, we loop over degrees of freedom M = 2, ..., 7 and add a density curve for each M to
the plot. We also adjust the line color for each iteration of the loop by setting col = M. At last, we
add a legend that displays degrees of freedom and the associated colors.

<!-- p.31 -->
CHAPTER 2. PROBABILITY THEORY
30
# plot the density for M=1
curve(dchisq(x, df = 1),
xlim = c(0, 15),
xlab = "x",
ylab = "Density",
main = "Chi-Square Distributed Random Variables")
# add densities for M=2,...,7 to the plot using a 'for()' loop
for (M in 2:7) {
curve(dchisq(x, df = M),
xlim = c(0, 15),
add = T,
col = M)
}
# add a legend
legend("topright",
as.character(1:7),
col = 1:7 ,
lty = 1,
title = "D.F.")
0
5
10
15
0.0
0.4
0.8
Chi−Square Distributed Random Variables
x
Density
D.F.
1
2
3
4
5
6
7
Increasing the degrees of freedom shifts the distribution to the right (the mode becomes larger) and
increases the dispersion (the distribution’s variance grows).
The Student t Distribution
Let Z be a standard normal variate, W a χ2
M random variable and further assume that Z and W are
independent. Then it holds that
Z
p
W/M
=: X ∼tM
and X follows a Student t distribution (or simply t distribution) with M degrees of freedom.

<!-- p.32 -->
CHAPTER 2. PROBABILITY THEORY
31
Similar to the χ2
M distribution, the shape of a tM distribution depends on M. t distributions are
symmetric, bell-shaped and look similar to a normal distribution, especially when M is large. This is
not a coincidence: for a sufficiently large M, the tM distribution can be approximated by the standard
normal distribution. This approximation works reasonably well for M ≥30. As we will illustrate later
by means of a small simulation study, the t∞distribution is the standard normal distribution.
A tM distributed random variable X has an expectation if M > 1 and it has a variance if M > 2.
E(X) =0, M > 1
(2.16)
Var(X) =
M
M −2, M > 2
(2.17)
Let us plot some t distributions with different M and compare them to the standard normal distribution.
# plot the standard normal density
curve(dnorm(x),
xlim = c(-4, 4),
xlab = "x",
lty = 2,
ylab = "Density",
main = "Densities of t Distributions")
# plot the t density for M=2
curve(dt(x, df = 2),
xlim = c(-4, 4),
col = 2,
add = T)
# plot the t density for M=4
curve(dt(x, df = 4),
xlim = c(-4, 4),
col = 3,
add = T)
# plot the t density for M=25
curve(dt(x, df = 25),
xlim = c(-4, 4),
col = 4,
add = T)
# add a legend
legend("topright",
c("N(0, 1)", "M=2", "M=4", "M=25"),
col = 1:4,
lty = c(2, 1, 1, 1))

<!-- p.33 -->
CHAPTER 2. PROBABILITY THEORY
32
−4
−2
0
2
4
0.0
0.1
0.2
0.3
0.4
Densities of t Distributions
x
Density
N(0, 1)
M=2
M=4
M=25
The plot illustrates what has been said in the previous paragraph: as the degrees of freedom increase,
the shape of the t distribution comes closer to that of a standard normal bell curve. Already for
M = 25, we find little difference to the standard normal density. If M is small, we find the distribution
to have heavier tails than a standard normal, i.e., it has a “fatter” bell shape.
The F Distribution
Another ratio of random variables important to econometricians is the ratio of two independent χ2
distributed random variables that are divided by their degrees of freedom M and n. The quantity
W/M
V/n ∼FM,n with W ∼χ2
M ,
V ∼χ2
n,
follows an F distribution with numerator degrees of freedom M and denominator degrees of freedom n,
denoted FM,n. The distribution was first derived by George Snedecor but was named in honor of Sir
Ronald Fisher.
By definition, the support of both PDF and CDF of an FM,n distributed random variable is R≥0.
Say we have an F distributed random variable Y with numerator degrees of freedom 3 and denominator
degrees of freedom 14 and are interested in P(Y ≥2). This can be computed with the help of the
function pf(). By setting the argument lower.tail to FALSE we ensure that R computes 1−P(Y ≤2),
i.e, the probability mass in the tail right of 2.
pf(2, df1 = 3, df2 = 14, lower.tail = F)
#> [1] 0.1603538
We can visualize this probability by drawing a line plot of the related density and adding a color
shading with polygon().
# define coordinate vectors for vertices of the polygon
x <- c(2, seq(2, 10, 0.01), 10)
y <- c(0, df(seq(2, 10, 0.01), 3, 14), 0)
# draw density of F_{3, 14}
curve(df(x ,3 ,14),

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
