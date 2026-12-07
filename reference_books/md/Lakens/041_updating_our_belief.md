# Bayesian statistics > Updating our belief

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 103-105. Cite as [Lakens/041_updating_our_belief.md p.N].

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

<!-- p.104 -->
Chapter 4. Bayesian statistics
even this extreme skeptic will become convinced that the coin will return heads most of the
time as well.
0.0
0.2
0.4
0.6
0.8
1.0
0
5
10
15
θ
Density
Bayes Factor: 0
Figure 4.1: Plot for a strongly informed prior, the likelihood, and the posterior.
We can now also see the difference between a likelihood inference approach and a Bayesian
inference approach. In likelihood inference, you can compare different values of p for the
same likelihood curve (e.g., p = 0.5 vs p = 0.8) and calculate the likelihood ratio. In Bayesian
inference, you can compare the difference between the prior and the posterior for the same
value of p, and calculate the Bayes Factor.
If you have never seen Bayes Factors before, you might find it difficult to interpret the
numbers. As with any guideline (e.g., interpreting effect sizes as small, medium, and large)
there is criticism on the use of benchmarks. On the other hand, you have to start somewhere
in getting a feel for what Bayes Factors mean. A Bayes factor between 1 and 3 is considered
‘not worth more than a bare mention’, larger than 3 (or smaller than 1/3) is considered
‘substantial’, and larger than 10 (or smaller than 1/10) is considered ‘strong’ (Jeffreys, 1939).
These labels refer to the increase in how much you believe a specific hypothesis, not in
the posterior belief in that hypothesis. If you think extra-sensory perception is extremely
implausible, a single study with a BF = 14 will increase your belief, but only to the point
where you think extra-sensory perception is “pretty much extremely implausible”.
Bayes factors are often promoted as an alternative to p-values. One stated benefit is that
they can provide support both for the alternative and the null (Dienes, 2014). However,
the same can be achieved with frequentist equivalence tests, as we will see in the chapter on
equivalence testing, and inferences based on Bayes factors and equivalence tests typically
94

<!-- p.105 -->
4.3. Preventing common misconceptions about Bayes Factors
lead to the same conclusions (Lakens et al., 2020). Another reason that some people give
to switch to Bayes factors instead of p-values is that, as we saw in Chapter 1 on p-values, p-
values are often misunderstood. However, not surprisingly, Bayes factors are at least as often
misunderstood and misused (Tendeiro et al., 2024; Wong et al., 2022). Statistical inferences
are hard, and thinking about probabilities is not something we get right by trusting our
intuition. We need to train ourselves to draw correct inferences, and switching to a different
approach to statistics will not prevent misuse.
4.3 Preventing common misconceptions about Bayes Factors
As more people have started to use Bayes Factors, we should not be surprised that misconcep-
tions about Bayes Factors have become common. A recent study shows that the percentage
of scientific articles that draw incorrect inferences based on observed Bayes Factors is dis-
tressingly high (Tendeiro et al., 2024; Wong et al., 2022), with 92% of articles demonstrating
at least one misconception about Bayes Factors.
4.3.1 Misunderstanding 1: Confusing Bayes Factors with Posterior Odds.
One common criticism by Bayesians of null hypothesis significance testing (NHST) is
that NHST quantifies the probability of the data (or more extreme data), given that the
null hypothesis is true, but that scientists should be interested in the probability that the
hypothesis is true, given the data. Cohen (1994) wrote:
What’s wrong with NHST? Well, among many other things, it does not
tell us what we want to know, and we so much want to know what we
want to know that, out of desperation, we nevertheless believe that it does!
What we want to know is “Given these data, what is the probability that
𝐻𝑂is true?”
One might therefore believe that Bayes factors tell us something about the probability
that a hypothesis true, but this is incorrect. A Bayes factor merely quantifies how much
we should update our belief in a hypothesis. If this hypothesis was extremely unlikely
(e.g., the probability that people have telepathy) then we might still believe it to be very
unlikely, even after computing a large Bayes factor in a single study demonstrating telepathy.
If we believed the hypothesis that people have telepathy was unlikely to be true (e.g., we
thought it was 99.9% certain telepathy was not true), then evidence for telepathy might only
increase our belief in telepathy to the extent that we now believe it is 98% unlikely. The
Bayes factor only corresponds to our posterior belief if we were initially perfectly uncertain
about the hypothesis being true or not. If both hypotheses were equally likely, and a Bayes
95
