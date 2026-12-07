# A Review of Statistics using R > Hypothesis Tests concerning the Population Mean

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 55-66. Cite as [ITER/013_hypothesis_tests_concerning_the_population_mean.md p.N].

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

<!-- p.56 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
55
The p-Value
Assume that the null hypothesis is true. The p-value is the probability of drawing data and observing a
corresponding test statistic that is at least as adverse to what is stated under the null hypothesis as
the test statistic actually computed using the sample data.
In the context of the population mean and the sample mean, this definition can be stated mathematically
in the following way:
p-value = PH0
h
|Y −µY,0| > |Y
act −µY,0|
i
,
(3.2)
In (3.2), Y
act is the sample mean for the data at hand (a value). In order to compute the p-value as in
(3.2), knowledge about the sampling distribution of Y (a random variable) when the null hypothesis
is true (the null distribution) is required. However, in most cases the sampling distribution and thus
the null distribution of Y are unknown. Fortunately, the CLT (see Key Concept 2.7) allows for the
large-sample approximation
Y ≈N(µY,0, σ2
Y ) ,
σ2
Y = σ2
Y
n ,
assuming the null hypothesis H0 : E(Y ) = µY,0 is true. With some algebra it follows for large n that
Y −µY,0
σY /√n ∼N(0, 1).
So in large samples, the p-value can be computed without knowledge of the exact sampling distribution
of Y using the above normal approximation.
Calculating the p-Value when the Standard Deviation is Known
For now, let us assume that σY is known. Then, we can rewrite (3.2) as
p-value = PH0
"
Y −µY,0
σY
 >

Y
act −µY,0
σY

#
(3.3)
= 2 · Φ
"
−

Y
act −µY,0
σY

#
.
(3.4)
The p-value is this area in the tails of the N(0, 1) distribution that lies beyond
±

Y
act −µY,0
σY
 ,
(3.5)
We now use R to visualize what is stated in (3.4) and (3.5). The next code chunk replicates Figure 3.1
of the book.
# plot the standard normal density on the interval [-4,4]
curve(dnorm(x),
xlim = c(-4, 4),
main = "Calculating a p-Value",
yaxs = "i",

<!-- p.57 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
56
xlab = "z",
ylab = "",
lwd = 2,
axes = "F")
# add x-axis
axis(1,
at = c(-1.5, 0, 1.5),
padj = 0.75,
labels = c(expression(-frac(bar(Y)ˆ"act"~-~bar(mu)["Y,0"], sigma[bar(Y)])),
0,
expression(frac(bar(Y)ˆ"act"~-~bar(mu)["Y,0"], sigma[bar(Y)]))))
# shade p-value/2 region in left tail
polygon(x = c(-6, seq(-6, -1.5, 0.01), -1.5),
y = c(0, dnorm(seq(-6, -1.5, 0.01)),0),
col = "steelblue")
# shade p-value/2 region in right tail
polygon(x = c(1.5, seq(1.5, 6, 0.01), 6),
y = c(0, dnorm(seq(1.5, 6, 0.01)), 0),
col = "steelblue")
Calculating a p−Value
z
−
Yact − µY,0
σY
0
Yact − µY,0
σY
Sample Variance, Sample Standard Deviation and Standard Error
If σ2
Y is unknown, it must be estimated. This can be done using the sample variance
s2
Y =
1
n −1
n
X
i=1
(Yi −Y )2.
(3.6)
Furthermore

<!-- p.58 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
57
sY =
v
u
u
t
1
n −1
n
X
i=1
(Yi −Y )2
(3.7)
is a suitable estimator for the standard deviation of Y . In R, sY is implemented in the function sd(),
see ?sd.
Using R we can illustrate that sY is a consistent estimator for σY , that is
sY
p
−→σY .
The idea here is to generate a large number of samples Y1, . . . , Yn where, Y ∼N(10, 9) say, estimate
σY using sY and investigate how the distribution of sY changes as n gets larger.
# vector of sample sizes
n <- c(10000, 5000, 2000, 1000, 500)
# sample observations, estimate using 'sd()' and plot the estimated distributions
sq_y <- replicate(n = 10000, expr = sd(rnorm(n[1], 10, 3)))
plot(density(sq_y),
main = expression("Sampling Distributions of" ~ s[Y]),
xlab = expression(s[y]),
lwd = 2)
for (i in 2:length(n)) {
sq_y <- replicate(n = 10000, expr = sd(rnorm(n[i], 10, 3)))
lines(density(sq_y),
col = i,
lwd = 2)
}
# add a legend
legend("topleft",
legend = c(expression(n == 10000),
expression(n == 5000),
expression(n == 2000),
expression(n == 1000),
expression(n == 500)),
col = 1:5,
lwd = 2)

<!-- p.59 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
58
2.95
3.00
3.05
3.10
0
5
10
15
Sampling Distributions of sY
sy
Density
n = 10000
n = 5000
n = 2000
n = 1000
n = 500
The plot shows that the distribution of sY tightens around the true value σY = 3 as n increases.
The function that estimates the standard deviation of an estimator is called the standard error of the
estimator. Key Concept 3.4 summarizes the terminology in the context of the sample mean.
Key Concept 3.4
The Standard Error of Y
Take an i.i.d. sample Y1, . . . , Yn. The mean of Y is consistently estimated by Y , the sample
mean of the Yi. Since Y is a random variable, it has a sampling distribution with variance σ2
Y
n .
The standard error of Y , denoted SE(Y ) is an estimator of the standard deviation of Y :
SE(Y ) = ˆσY = sY
√n.
The caret (^) over σ indicates that ˆσY is an estimator for σY .
As an example to underpin Key Concept 3.4, consider a sample of n = 100 i.i.d. observations of
the Bernoulli distributed variable Y with success probability p = 0.1. Thus E(Y ) = p = 0.1 and
Var(Y ) = p(1 −p). E(Y ) can be estimated by Y , which then has variance
σ2
Y = p(1 −p)/n = 0.0009
and standard deviation
σY =
p
p(1 −p)/n = 0.03.
In this case the standard error of Y can be estimated by
SE(Y ) =
q
Y (1 −Y )/n.
Let us check whether Y and SE(Y ) estimate the respective true values, on average.

<!-- p.60 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
59
# draw 10000 samples of size 100 and estimate the mean of Y and
# estimate the standard error of the sample mean
mean_estimates <- numeric(10000)
se_estimates <- numeric(10000)
for (i in 1:10000) {
s <- sample(0:1,
size = 100,
prob = c(0.9, 0.1),
replace = T)
mean_estimates[i] <- mean(s)
se_estimates[i] <- sqrt(mean(s) * (1 - mean(s)) / 100)
}
mean(mean_estimates)
#> [1] 0.100233
mean(se_estimates)
#> [1] 0.02958415
Both estimators seem to be unbiased for the true parameters. In fact, this is true for the sample mean,
but not for SE(Y ). However, both estimators are consistent for the true parameters.
Calculating the p-value When the Standard Deviation is Unknown
When σY is unknown, the p-value for a hypothesis test concerning µY using Y can be computed by
replacing σY in (3.4) by the standard error SE(Y ) = ˆσY . Then,
p-value = 2 · Φ
 
−

Y
act −µY,0
SE(Y )

!
.
This is easily done in R:
# sample and estimate, compute standard error
samplemean_act <- mean(
sample(0:1,
prob = c(0.9, 0.1),
replace = T,
size = 100))
SE_samplemean <- sqrt(samplemean_act * (1 - samplemean_act) / 100)
# null hypothesis
mean_h0 <- 0.1
# compute the p-value
pvalue <- 2 * pnorm(- abs(samplemean_act - mean_h0) / SE_samplemean)
pvalue
#> [1] 0.2396777

<!-- p.61 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
60
Later in the book, we will encounter more convenient approaches to obtain t-statistics and p-values
using R.
The t-statistic
In hypothesis testing, the standardized sample average
t = Y −µY,0
SE(Y )
(3.8)
is called a t-statistic. This t-statistic plays an important role in testing hypotheses about µY . It is a
prominent example of a test statistic.
Implicitly, we already have computed a t-statistic for Y in the previous code chunk.
# compute a t-statistic for the sample mean
tstatistic <- (samplemean_act - mean_h0) / SE_samplemean
tstatistic
#> [1] -1.175793
Using R we can illustrate that if µY,0 equal the true value, that is, if the null hypothesis is true, (3.8) is
approximately N(0, 1) distributed when n is large.
# prepare empty vector for t-statistics
tstatistics <- numeric(10000)
# set sample size
n <- 300
# simulate 10000 t-statistics
for (i in 1:10000) {
s <- sample(0:1,
size = n,
prob = c(0.9, 0.1),
replace = T)
tstatistics[i] <- (mean(s)-0.1)/sqrt(var(s)/n)
}
In the simulation above we estimate the variance of the Yi using var(s). This is more general than
mean(s)*(1-mean(s)) since the latter requires that the data are Bernoulli distributed and that we
know this.
# plot density and compare to N(0,1) density
plot(density(tstatistics),
xlab = "t-statistic",
main = "Estimated Distribution of the t-statistic when n=300",
lwd = 2,
xlim = c(-4, 4),
col = "steelblue")
# N(0,1) density (dashed)

<!-- p.62 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
61
curve(dnorm(x),
add = T,
lty = 2,
lwd = 2)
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
Estimated Distribution of the t−statistic when n=300
t−statistic
Density
Judging from the plot, the normal approximation works reasonably well for the chosen sample size.
This normal approximation has already been used in the definition of the p-value, see (3.8).

<!-- p.63 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
62
Hypothesis Testing with a Prespecified Significance Level
Key Concept 3.5
The Terminology of Hypothesis Testing
In hypothesis testing, two types of mistakes are possible:
1. The null hypothesis is rejected although it is true (type-I-error)
2. The null hypothesis is not rejected although it is false (type-II-error)
The significance level of the test is the probability to commit a type-I-error we are willing
to accept in advance. E.g., using a prespecified significance level of 0.05, we reject the null
hypothesis if and only if the p-value is less than 0.05. The significance level is chosen before the
test is conducted.
An equivalent procedure is to reject the null hypothesis if the observed test statistic is, in
absolute value terms, larger than the critical value of the test statistic. The critical value is
determined by the significance level chosen and defines two disjoint sets of values which are
called acceptance region and rejection region. The acceptance region contains all values of the
test statistic for which the test does not reject while the rejection region contains all the values
for which the test does reject.
The p-value is the probability that, in repeated sampling under the same conditions, a test
statistic is observed that provides just as much evidence against the null hypothesis as the test
statistic actually observed.
The actual probability that the test rejects the true null hypothesis is called the size of the test.
In an ideal setting, the size equals the significance level.
The probability that the test correctly rejects a false null hypothesis is called power.
Reconsider the pvalue computed further above:
# check whether p-value < 0.05
pvalue < 0.05
#> [1] FALSE
The condition is not fulfilled so we do not reject the null hypothesis correctly.
When working with a t-statistic instead, it is equivalent to apply the following rule:
Reject H0 if |tact| > 1.96.
We reject the null hypothesis at the significance level of 5% if the computed t-statistic lies beyond
the critical value of 1.96 in absolute value terms. 1.96 is the 0.975-quantile of the standard normal
distribution.
# check the critical value
qnorm(p = 0.975)
#> [1] 1.959964
# check whether the null is rejected using the t-statistic computed further above

<!-- p.64 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
63
abs(tstatistic) > 1.96
#> [1] FALSE
Just like using the p-value, we cannot reject the null hypothesis using the corresponding t-statistic. Key
Concept 3.6 summarizes the procedure of performing a two-sided hypothesis test about the population
mean E(Y ).
Key Concept 3.6
Testing the Hypothesis E(Y ) = µY,0 Against the Alternative E(Y )̸ = µY,0
1. Estimate µY using Y and compute the standard error of Y , SE(Y ).
2. Compute the t-statistic.
3. Compute the p-value and reject the null hypothesis at the 5% level of significance if the
p-value is smaller than 0.05 or, equivalently, if
tact > 1.96.
One-sided Alternatives
Sometimes we are interested in testing if the mean is bigger or smaller than some value hypothesized
under the null. To stick to the book, take the presumed wage gap between well and less educated
working individuals. Since we anticipate that such a differential exists, a relevant alternative (to the null
hypothesis that there is no wage differential) is that well educated individuals earn more, i.e., that the
average hourly wage for this group, µY is bigger than µY,0, the average wage of less educated workers
which we assume to be known here for simplicity (Section 3.5 discusses how to test the equivalence of
to unknown population means).
This is an example of a right-sided test and the hypotheses pair is chosen to be
H0 : µY = µY,0 vs H1 : µY > µY,0.
We reject the null hypothesis if the computed test-statistic is larger than the critical value 1.64, the
0.95-quantile of the N(0, 1) distribution. This ensures that 1 −0.95 = 5% probability mass remains
in the area to the right of the critical value. As before, we can visualize this in R using the function
polygon().
# plot the standard normal density on the domain [-4,4]
curve(dnorm(x),
xlim = c(-4, 4),
main = "Rejection Region of a Right-Sided Test",
yaxs = "i",
xlab = "t-statistic",
ylab = "",
lwd = 2,
axes = "F")
# add the x-axis
axis(1,
at = c(-4, 0, 1.64, 4),
padj = 0.5,
labels = c("", 0, expression(Phiˆ-1~(.95)==1.64), ""))

<!-- p.65 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
64
# shade the rejection region in the left tail
polygon(x = c(1.64, seq(1.64, 4, 0.01), 4),
y = c(0, dnorm(seq(1.64, 4, 0.01)), 0),
col = "darkred")
Rejection Region of a Right−Sided Test
t−statistic
0
Φ−1 (0.95) = 1.64
Analogously, for the left-sided test we have
H0 : µY = µY,0 vs. H1 : µY < µY,0.
The null is rejected if the observed test statistic falls short of the critical value which, for a test at the
0.05 level of significance, is given by −1.64, the 0.05-quantile of the N(0, 1) distribution. 5% probability
mass lies to the left of the critical value.
It is straightforward to adapt the code chunk above to the case of a left-sided test. We only have to
adjust the color shading and the tick marks.
# plot the the standard normal density on the domain [-4,4]
curve(dnorm(x),
xlim = c(-4, 4),
main = "Rejection Region of a Left-Sided Test",
yaxs = "i",
xlab = "t-statistic",
ylab = "",
lwd = 2,
axes = "F")
# add x-axis
axis(1,
at = c(-4, 0, -1.64, 4),
padj = 0.5,
labels = c("", 0, expression(Phiˆ-1~(.05)==-1.64), ""))
# shade rejection region in right tail

<!-- p.66 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
65
polygon(x = c(-4, seq(-4, -1.64, 0.01), -1.64),
y = c(0, dnorm(seq(-4, -1.64, 0.01)), 0),
col = "darkred")
Rejection Region of a Left−Sided Test
t−statistic
Φ−1 (0.05) = −1.64 0
3.4
Confidence Intervals for the Population Mean
As mentioned before, we will never estimate the exact value of the population mean of Y using a
random sample. However, we can compute confidence intervals for the population mean. In general, a
confidence interval for an unknown parameter is a recipe that, in repeated samples, yields intervals that
contain the true parameter with a prespecified probability, the confidence level. Confidence intervals
are computed using the information available in the sample. Since this information is the result of a
random process, confidence intervals are random variables themselves.
Key Concept 3.7 shows how to compute confidence intervals for the unknown population mean E(Y ).
