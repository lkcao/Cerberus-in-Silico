# Bayesian statistics > Bayes factors

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 100-103. Cite as [Lakens/040_bayes_factors.md p.N].

<!-- p.100 -->
Chapter 4. Bayesian statistics
Although frequentist statistics is by far the dominant approach in science, it is important to
have had at least rudimentary exposure to Bayesian statistics during any statistics training.
Bayesian statistics is especially useful when inferences are made in cases where the data under
investigation are unique, and there is no frequentist probability, which is typically defined
as the limit of a variable averaged over many trials. For example, the question might not
be how often Lucy lies on average, but whether Lucy is lying in this specific instance about
the existence of Narnia. When we do research, we often start with a prior belief that a
hypothesis is true. After collecting data, we can use this data to update our prior beliefs.
Bayesian statistics allows you to update prior beliefs into posterior probabilities in a logically
consistent manner. Before we have collected data, the prior odds of Hypothesis 1 (𝐻1)
over the null-hypothesis (𝐻0) are P(𝐻1)/P(𝐻0). After we have collected data, we have the
posterior odds P(𝐻1|D)/P(𝐻0|D), which you can read as the probability of 𝐻1, given the
data, divided by the probability of 𝐻0, given the data. There are different approaches to
Bayesian statistics. We will first discuss Bayes factors, and then Bayesian estimation.
4.1 Bayes factors
One approach in Bayesian statistics focuses on the comparison of different models that might
explain the data. In this model comparison approach to Bayesian statistics the probability of
dataunderaspecifiedmodel(P(D|𝐻0))isanumberthatexpressedwhatissometimesreferred
to as the absolute evidence, and more formally referred to as a marginal likelihood. The
marginal likelihood uses prior probabilities to average the likelihood across the parameter
space. For example, assume we have a simple model M that is based on a single parameter,
that can take on two values, X and Y, and that a priori we believe the probability of both
values is P(X) = 0.4 and P(Y) = 0.6. We collect data, and calculate the likelihood for both
these parameter values, which is P(D|X) = 0.02 and P(D|Y ) = 0.08. The marginal likelihood
of our model M is then P(D|M) = 0.4 × 0.02 + 0.6 × 0.08 = 0.056. Most often, models
have continuously varying parameters, and the marginal likelihood formula is based on an
integral, but the idea remains the same.
A comparison of two models is based on the relative evidence that the data provides for each
model. The relative evidence is calculated by dividing the marginal likelihood for one model
by the marginal likelihood for to other, and this ratio of relative evidence based on these
marginal likelihoods is called the Bayes factor. Bayes factors are the Bayesian equivalent
of hypothesis tests (Dienes, 2008; Kass & Raftery, 1995). The Bayes factor represents how
much we have updated our beliefs, based on observing the data. We can express Bayes factors
to indicate how much more likely 𝐻1 has become given the data compared to 𝐻0 (often
indicated by 𝐵𝐹10) or as how much more likely 𝐻0 has become compared to 𝐻1 (𝐵𝐹01), and
𝐵𝐹10 = 1/𝐵𝐹01. Similar to a likelihood ratio of 1, a Bayes factor of 1 does not change our
beliefs in favor of one model compared to the other model. A very large Bayes factor for
𝐻1 over 𝐻0 increases our belief in 𝐻1 relative to 𝐻0, and a Bayes factor close to 0 increases
our belief in 𝐻0 relative to 𝐻1. If our prior belief in 𝐻1 was very, very low (e.g., your belief in
90

<!-- p.101 -->
4.1. Bayes factors
unicorns) even a large Bayes Factor that supports the presence of a unicorn might not yet
convince you that unicorns are real – but you have updated your belief in unicorns, and now
believe they are at least more likely then they were before (even if you still think unicorns
are very unlikely to exist). The contribution of the Bayes Factor and the prior in calculating
the posterior odds is clear in the following formula:
𝑃(𝐻1|𝐷)
𝑃(𝐻0|𝐷) = 𝑃(𝐷|𝐻1)
𝑃(𝐷|𝐻0) × 𝑃(𝐻1)
𝑃(𝐻0)
𝑃𝑜𝑠𝑡𝑒𝑟𝑖𝑜𝑟𝑃𝑟𝑜𝑏𝑎𝑏𝑖𝑙𝑖𝑡𝑦= 𝐵𝑎𝑦𝑒𝑠𝐹𝑎𝑐𝑡𝑜𝑟× 𝑃𝑟𝑖𝑜𝑟𝑃𝑟𝑜𝑏𝑎𝑏𝑖𝑙𝑖𝑡𝑦
A Bayesian analysis of data requires specifying the prior. Here, we will continue our ex-
ample based on a binomial probability, such as a coin flip. In the likelihood example, we
compared two point hypotheses (e.g., p = 0.5 vs. p = 0.8). In Bayesian statistics, parameters
are considered to be random variables, and the uncertainty or degree of belief with respect
to the parameters is quantified by probability distributions.
A binomial probability lies between 0 and 1. You could draw any probability density you
want over 0 and 1, and turn it into a prior, but for good reasons (simplicity, mostly) a
beta-prior is often used for binomial probabilities. The shape of the beta-prior depends
on two parameters, 𝛼and 𝛽. Note that these are the same Greek letters used for the Type 1
error rate and Type 2 error rate, but that is purely coincidental! The 𝛼and 𝛽in binomial
probabilities are unrelated to error rates, and the use of the same letters is mainly due to a
lack of creativity among statisticians and the limited choice the alphabet gives us. It also
does not help that the distribution of which 𝛽is one of the parameters is called the Beta
distribution. Try to keep these different betas apart! The probability density function is:
𝑓(𝑥; 𝛼, 𝛽) =
1
𝐵(𝛼, 𝛽)𝑥𝛼−1(1 −𝑥)𝛽−1
where B(𝛼, 𝛽) is the beta function. Understanding the mathematical basis of this function
is beyond the scope of this chapter, but you can read more on Wikipedia or Kruschke’s
book on Doing Bayesian Data Analysis (Kruschke, 2014). The beta prior for a variety of
values for 𝛼and 𝛽can be explored in the interactive visualization below. Each panel shows a
different Beta distribution; you can adjust 𝛼and 𝛽freely to see how the shape changes, and
the mean and mode update automatically.
An interactive Beta distribution visualization is available in the online version of this book.
These beta densities reflect different types of priors. Let’s imagine that you are approached
by a street merchant who tries to sell you a special coin with heads and tails that, when
flipped, will almost always turn up heads. The 𝛼= 1, 𝛽= 1 prior is what a newborn baby
would have as a prior, without any idea of what to expect when you flip a coin, and thus
every value of p is equally likely. The 𝛼= 1, 𝛽= 1/2 prior is what a true believer would have
as a prior. The sales merchant tells you the coin will turn up heads almost every time, and
91

<!-- p.102 -->
Chapter 4. Bayesian statistics
thus, you believe it will turn up heads almost every time. The 𝛼= 4, 𝛽= 4, and the 𝛼= 100,
𝛽= 100 priors are for slightly and extremely skeptical people. With an 𝛼= 4, 𝛽= 4 prior, you
expect the coin will be fair, but you are willing to believe a wide range of other true values
is possible (the curve is centered on 0.5, but the curve is wide, allowing for very high and
low values of p). With the 𝛼= 100, 𝛽= 100 prior you are really convinced coins are fair, and
believe there will be only a very slight bias, at most (the curve is again centered on 0.5, and a
skeptic believes that p will lie between 0.4 and 0.6 – a much narrower range compared to
the slightly skeptic individual).
Let’s assume the newborn baby, the true believer, the slight skeptic, and the extreme skeptic
all buy the coin, flip it n = 20 times, and observe x = 10 heads. This outcome can be plotted
as a binomial distribution with 10 heads out of 20 trials, or as a Beta(11, 11) distribution.
The newborn baby had a prior Beta distribution with 𝛼= 1 and 𝛽= 1, which equals a bino-
mial likelihood distribution for 0 heads out of 0 trials. The posterior is a Beta distribution
with Beta(𝛼∗, 𝛽∗), where:
𝛼∗= 𝛼+ 𝑥= 1 + 10 = 11
𝛽∗= 𝛽+ (𝑛−𝑥) = 1 + 20 −10 = 11
Or calculating these values more directly from the 𝛼and 𝛽of the prior and likelihood:
𝛼∗= 𝛼prior + 𝛼likelihood −1 = 1 + 11 −1 = 11
𝛽∗= 𝛽prior + 𝛽likelihood −1 = 1 + 11 −1 = 11
Thus, the posterior distribution for the newborn is a Beta(11,11) distribution. This equals
a binomial likelihood function for 10 heads out of 20 trials, or Beta(11,11) distribution.
In other words, the posterior distribution is identical to the likelihood function when a
uniform prior is used.
The interactive visualization below shows how each prior is updated to a posterior after
observing the data. In each panel the grey line is the prior, the blue dashed line is the
likelihood, and the red line is the posterior. Use the n (flips) and x (heads) inputs to see
how the prior, likelihood, and posterior shift with different data. The default is n = 20, x
= 10. Note that the Strong Believer uses a Beta(10, 0.5) prior — strong enough that with
only 20 flips the posterior remains biased toward heads even when exactly 50% heads are
observed.
An interactive Bayesian updating visualization is available in the online version of this book.
92

<!-- p.103 -->
4.2. Updating our belief
For the strong believer the posterior is pulled noticeably toward the prior: the data show
50% heads, but the posterior still leans toward heads because the prior carries substantial
weight (Beta(10, 0.5) is equivalent to having previously seen around 9 extra heads with little
counter-evidence). The slight skeptic and the strong skeptic end up with a much stronger
belief in a fair coin after observing the data than the newborn and the strong believer, but
primarily because they already started with a stronger prior that the coin was fair.
4.2 Updating our belief
Now that we have a distribution for the prior, and a distribution for the posterior, we can
compare where the posterior is higher than the prior to see for which values of p our belief
has increased. Everywhere where the posterior (red) is higher than the prior (grey), our belief
in that value of p has increased.
The Bayes Factor quantifies this change in relative evidence at a specific point null 𝐻0. It
is simply the value of the posterior distribution at 𝐻0 divided by the value of the prior
distribution at 𝐻0 — a ratio known as the Savage-Dickey density ratio. For the newborn
baby’s prior of Beta(1, 1) and 10 heads out of 20 flips, where 𝐻0: p = 0.5:
𝐵𝐹10 = Beta(𝑝= 0.5, 11, 11)
Beta(𝑝= 0.5, 1, 1)
= 3.70
1
= 3.70
Use the interactive calculator below to explore how the Bayes Factor changes with different
priors and data. The grey line is the prior, the blue dashed line is the likelihood (which is
only visible if you change the settings from a uniform to an informed prior), and the red line
is the posterior. The grey dot marks the prior density at 𝐻0, the red dot marks the posterior
density at 𝐻0, and the dashed segment between them illustrates the ratio that gives 𝐵𝐹10.
An interactive Bayes Factor calculator is available in the online version of this book.
We see that for the newborn, p = 0.5 has become more probable, but so has p = 0.4. Now
let’s examine the curves for the extreme skeptic, who believes the coin is fair with a prior
of Beta(100, 100), buys the coin, and flips it 100 times. Surprisingly, the coin comes up
heads 90 out of 100 flips. The plot of the prior, likelihood, and posterior now looks much
more extreme, because we had a very informed prior, and extremely different data. We see
the grey prior distribution, the dashed blue likelihood based on the data, and the posterior
distribution in black. The Bayes factor of 0 (note that the value is rounded, and is extremely
small, but not exactly zero) represents the substantial drop in belief that the coin is fair –
indeed, this now seems an untenable hypothesis, even for the extreme skeptic. It shows how
data can update your belief. Where a newborn would now completely believe that the true
p for the coin is somewhere around 0.9, the extreme skeptic has more reason to believe the p
is around 0.65, due to the strong prior conviction that the coin is fair. Given enough data,
93
