# Bayesian statistics > Preventing common misconceptions about Bayes Factors > Misunderstanding 1: Confusing Bayes Factors with Posterior Odds.

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 105-106. Cite as [Lakens/043_misunderstanding_1_confusing_bayes_factors_with.md p.N].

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

<!-- p.106 -->
Chapter 4. Bayesian statistics
factor indicates we should update our belief in such a way that the alternative hypothesis
is three times more likely than the null hypothesis, only then would we end up believing
the alternative hypothesis is exactly three times more likely than the null hypothesis. One
should therefore not conclude that, for example, given a BF of 10, the alternative hypothesis
is more likely to be true than the null hypothesis. The correct claim is that people should
update their belief in the alternative hypothesis by a factor of 10.
4.3.2 Misunderstanding 2: Failing to interpret Bayes Factors as relative evi-
dence.
One benefit of Bayes factors that is often mentioned by Bayesians is that, unlike NHST,
Bayes factors can provide support for the null hypothesis, and thereby falsify predictions. It
is true that NHST can only reject the null hypothesis (that is, it can never accept the null
hypothesis), although it is important to add that in frequentist statistics equivalence tests
can be used to reject the alternative hypothesis, and therefore there is no need to switch to
Bayes factors to meaningfully interpret the results of non-significant null hypothesis tests.
Bayes factors quantify support for one hypothesis relative to another hypothesis. As with
likelihood ratios (and as illustrated in Figure 3.7), it is possible that one hypothesis is sup-
ported more than another hypothesis, while both hypotheses are actually false. It is incorrect
to interpret Bayes factors in an absolute manner, for example by stating that a Bayes factor
of 0.09 provides support for the null hypothesis. The correct interpretation is that the Bayes
factor provides relative support for 𝐻0 compared to H1. With a different alternative model,
the Bayes factor would change. As with a significant equivalence test, even a Bayes factor
strongly supporting 𝐻0 does not mean there is no effect at all; there could be a true, but
small, effect.
For example, after Daryl Bem (2011) published 9 studies demonstrating support for pre-
cognition (that is, conscious cognitive awareness of a future event that could not otherwise
be known) a team of Bayesian statisticians re-analyzed the studies, and concluded “Out
of the 10 critical tests, only one yields “substantial” evidence for 𝐻1, whereas three yield
“substantial” evidence in favor of H0. The results of the remaining six tests provide evidence
that is only “anecdotal”” (Wagenmakers et al., 2011). In a reply, Bem and Utts (2011) reply
by arguing that the set of studies provide convincing evidence for the alternative hypothesis,
if the Bayes factors are computed as relative evidence between the null hypothesis and a more
realistically specified alternative hypothesis, where the effects of pre-cognition are expected
to be small. This back-and-forth illustrates how Bayes factors are relative evidence, and a
change in the alternative model specification changes whether the null or the alternative
hypothesis receives relatively more support given the data.
96
