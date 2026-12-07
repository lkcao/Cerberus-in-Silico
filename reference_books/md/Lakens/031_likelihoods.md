# Likelihoods

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 81-86. Cite as [Lakens/031_likelihoods.md p.N].

<!-- p.81 -->
3
Likelihoods
In addition to frequentist and Bayesian approaches to statistical inferences, likelihoods
provide a third approach to statistical inferences (Dienes, 2008; Pawitan, 2001). Like
Bayesian approaches, which will be discussed in the next chapter, likelihoodists are interested
in quantifying a measure of relative evidence when comparing two models or hypotheses.
Unlike Bayesians, however, they are not too enthusiastic about the idea of incorporating
prior information into their statistical inferences. As the likelihoodists Taper and Lele (2011)
write:
It is not that we believe that Bayes’ rule or Bayesian mathematics is
flawed, but that from the axiomatic foundational definition of probabil-
ity Bayesianism is doomed to answer questions irrelevant to science. We
do not care what you believe, we barely care what we believe, what we are
interested in is what you can show.
Likelihoodists are interested in a measure of relative evidence. Unlike the Fisherian fre-
quentist approach, where only 𝐻0 is specified, and lower p-values that are less compatible
with the null model are interpreted as evidence against the null, likelihoodists specify a
null and an alternative model, and quantify the relative likelihood of the data under both
models. The Neyman-Pearson approach, in which 𝐻0 and 𝐻1 are specified, is concerned
with making decisions about how to act, and does not aim to quantify evidence. At the
same time, likelihood functions are an important part of both frequentist and Bayesian
approaches. In the Neyman-Pearson approach, likelihoods play an important role through
the Neyman-Pearson lemma, which shows that the likelihood ratio test is the most powerful
test of 𝐻0 against 𝐻1. The Neyman-Pearson lemma is used to determine the critical value
to reject a hypothesis. In Bayesian approaches, the likelihood is combined with a prior to
compute a posterior probability distribution.
71

<!-- p.82 -->
Chapter 3. Likelihoods
We can use likelihood functions to make inferences about unknown quantities. Let’s
imagine you flip a coin 10 times, and it turns up heads 8 times. What is the true probability
(which is sometimes indicated by the Greek letter 𝜃(theta), but we will use p in this chapter)
of this coin landing on heads?
The binomial probability of observing k successes in n studies is:
𝑃𝑟(𝑘; 𝑛, 𝑝) =
𝑛!
𝑘! (𝑛−𝑘)!𝑝𝑘(1 −𝑝)𝑛−𝑘
where p is the probability of a success, k is the observed number of successes, and n is the
number of trials. The first term indicates the number of possible combinations of results
(e.g., you could start out with eight successes, end with eight successes, or observe any of the
other possible combinations of eight successes and two failures), which is multiplied by the
probability of observing one success in each of the trials, which is then multiplied by the
probability of observing no success in each of the remaining trials.
Let’s assume you expect this is a fair coin. What is the binomial probability of observing 8
heads out of 10 coin flips, when p = 0.5? The answer is:
𝑃𝑟(8; 10, 0.5) =
10!
8! (10 −8)! ∗0.58 ∗(1 −0.5)10−8
In R this probability is computed as:
factorial(10) / (factorial(8) * (factorial(10 - 8))) * 0.5^8 * (1 - 0.5)^(10 - 8)
or by using the function:
dbinom(x = 2, size = 10, prob = 0.5)
Let’s assume we don’t have any other information about this coin. (You might believe most
coins are fair; such priors will be discussed when we talk about Bayesian statistics in the next
chapter). When computing a probability, we assume the model to be known, and compute
the probability of observing a specific outcome. The equation Pr(k;n,p) gives the probability
of observing k successes from n trials when a coin’s probability of success is p. But based
on the data we have observed, we can ask the reversed question: which value of p will make
the observed data most likely? When computing a likelihood, we assume the data to be
known, and make an inference about the most likely parameter for the model. To answer
this question, we can plug in the values for k and n and find which value of p maximizes this
function. Ronald Fisher called this maximum likelihood estimation. This is considered
one of the most important developments in statistics in 20th century, and Fisher published
his first paper on this topic in 1912 as a third-year undergraduate when he was 22 years old
72

<!-- p.83 -->
(Aldrich, 1997)). Since p can be any value between 0 and 1, we can plot all values in what is
known as the likelihood function, so that we can see the maximum more easily.
0.0
0.2
0.4
0.6
0.8
1.0
0.00
0.10
0.20
0.30
p
Likelihood
Figure 3.1: Binomial likelihood function for 8 successes in 10 trials.
The likelihood is plotted for all possible values of p (from 0 to 1). It should not be surprising
that given the data we have observed, the most likely value for the true parameter is 8 out of
10, or p = 0.8, with a likelihood of 0.30 (the highest point on the y-axis). In this example,
p = 0.8 is called the maximum likelihood estimator. It is important to know that the
likelihood itself has no meaning in isolation. In this sense, it differs from a probability. But
we can compare likelihoods of the same function across different values of p. You can read
off any other value of the likelihood for any other p, and see that given the observed data,
low values of p (e.g., 0.2) are not very likely.
There is a subtle difference between a probability and a likelihood. In colloquial language,
you can use both terms to mean the same thing, but in statistics they refer to different ways
of looking at the same problem. Note how the equation for Pr involves both information
about the data (k, n) and information about the parameter (p). To compute a probability,
we view p as fixed (for instance, for a fair coin, we plug in p = 0.5) and then estimate the
probability of different outcomes (k, n). The resulting function is the probability mass
function. To compute the likelihood, we instead view the observed data as fixed (e.g.,
observing 5 heads out of 10 coin tosses), and we view Pr as a function of p, estimating the
value that maximizes the likelihood of a particular sample.
Likelihoods are an example of statistical inference: We have observed some data, and we use
this data to draw an inference about different population parameters. More formally, the
73

<!-- p.84 -->
Chapter 3. Likelihoods
likelihood function is the (joint) density function evaluated at the observed data. Likelihood
functions can be calculated for many different models (for example, binomial distributions,
or normal distributions; see Millar (2011)). This approach is called likelihoodist statistics,
or likelihoodism, and it is distinct from frequentist and Bayesian approaches to statistics,
as it directly uses the likelihood function to make inferences.
When a mix of heads and tails has been observed, the likelihood curve rises and falls, as it
is not possible that the coin can only come up heads or tails (after all, both have already
been observed). If 10 heads or 0 heads are observed, the likelihood curve peaks at the far left
or right of the x-axis. When we plot the likelihood curves for 0 heads in 10 coin flips, the
likelihood curve looks like Figure 3.2.
0.0
0.2
0.4
0.6
0.8
1.0
0.0
0.4
0.8
p
Likelihood
Figure 3.2: Binomial likelihood function for 0 successes in 10 trials.
Likelihoods can easily be combined. Imagine we have two people flipping the same coin
independently. One person observes 8 heads out of 10 flips, and the other observes 4 heads
outof10flips. Youmightexpectthatthisshouldgivethesamelikelihoodcurveasoneperson
flipping a coin 20 times, and observing 12 heads, and indeed, it does. In the plot below,
all likelihood curves are standardized by dividing each curve by its maximum likelihood.
This is why all curves now have a maximum of 1, and we can more easily compare different
likelihood curves.
74

<!-- p.85 -->
0.0
0.2
0.4
0.6
0.8
1.0
0.0
0.4
0.8
Likelihood Function
p
Likelihood
4/10 heads
12/20 heads
8/10 heads
Figure 3.3: Combining likelihoods.
The curve on the left is for 4 out of 10 heads, while the one on the right is for 8 out of
10 heads. The black dotted curve in the middle is for 12 out of 20 heads. The grey curve,
directly beneath the 12 out of 20 heads curve, is calculated by multiplying the likelihood
curves: 𝐿(𝑝𝑐𝑜𝑚𝑏𝑖𝑛𝑒𝑑) = 𝐿(𝑝= 0.8)/𝐿(𝑝= 0.4).
In Figure 3.4 we see likelihood curves for 10, 100, and 1000 coin flips, which yield 5, 50,
and 500 heads, respectively. The likelihood curves are again standardized to make them
more easily comparable. As the sample size increases, the curves become more narrow (the
dashed line is for n = 10, the dotted line is for n = 100, and the solid line is for n = 1000).
This means that as the sample size increases, our data become increasingly less likely under
population parameters further removed from the observed number of heads. In other words,
we have collected increasingly strong evidence for p = 0.5, compared to most other possible
population parameters.
75

<!-- p.86 -->
Chapter 3. Likelihoods
0.0
0.2
0.4
0.6
0.8
1.0
0.0
0.4
0.8
Likelihood Curve for N = 10, 100, and 1000
p
Likelihood
5/10 heads
50/100 heads
500/1000 heads
Figure 3.4: Likelihood function for 5/10, 50/100 and 500/1000 heads in coin flips.
3.1 Likelihood ratios
We can use the likelihood function to compare possible values of p. For example, we might
believe the coin we flipped was fair, even though we flipped eight out of ten heads. A fair
coin will have p = 0.5, while we observed p = 0.8. The likelihood function allows us to
compute the relative likelihood for different possible parameters. How much more likely is
our observed data under the hypothesis that this is an unfair coin that will on average turn
up heads 80% of the time, compared to the alternative theory that this is a fair coin which
should turn up heads 50% of the time?
We can calculate the likelihood ratio:
𝐿(𝑝= 0.8)
𝐿(𝑝= 0.5)
Which is 0.302/0.044 = 6.87. In the plot, both circles show the points on the likelihood
curve for L(p = 0.5) and L(p = 0.8).
76
