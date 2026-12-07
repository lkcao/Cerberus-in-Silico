# Bayesian statistics > Preventing common misconceptions about Bayes Factors > Misunderstanding 3: Not specifying the null and/or alternative model.

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 106-107. Cite as [Lakens/045_misunderstanding_3_not_specifying_the_null_and_o.md p.N].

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

<!-- p.107 -->
4.3. Preventing common misconceptions about Bayes Factors
4.3.3 Misunderstanding 3:
Not specifying the null and/or alternative
model.
Given that Bayes factors are relative evidence for or against one model compared to another
model, it might be surprising that many researchers fail to specify the alternative model
to begin with when reporting their analysis. And yet, in a systematic review of how psy-
chologists use Bayes factors, van de Schoot et al. (2017) found that “31.1% of the articles
did not even discuss the priors implemented”. Whereas in a null hypothesis significance
test researchers do not need to specify the model that the test is based on, as the test is by
definition a test against an effect of 0, and the alternative model consists of any non-zero
effect size (in a two-sided test), this is not true when computing Bayes factors. The null
model when computing Bayes factors is often (but not necessarily) a point null as in NHST,
but the alternative model is typically only one of many possible alternative hypotheses that
a researcher could test against. It has become common to use ‘default’ priors, but as with
any heuristic, defaults will most often give an answer to a nonsensical question, and quickly
become a form of mindless statistics. When introducing Bayes factors as an alternative to
frequentist t-tests, Rouder et al. (2009) write:
This commitment to specify judicious and reasoned alternatives places a
burden on the analyst. We have provided default settings appropriate
to generic situations. Nonetheless, these recommendations are just that
and should not be used blindly. Moreover, analysts can and should
consider their goals and expectations when specifying priors. Simply put,
principled inference is a thoughtful process that cannot be performed by
rigid adherence to defaults.
The priors used when computing a Bayes factor should therefore be both specified and
justified.
4.3.4 Misunderstanding 4: Claims based on Bayes Factors do not require er-
ror control.
In a paper with the provocative title “Optional stopping: No problem for Bayesians” Rouder
(2014) argues that “Researchers using Bayesian methods may employ optional stopping in
their own research and may provide Bayesian analysis of secondary data regardless of the
employed stopping rule.” A reader who merely read the title and abstract of that paper might
come to the conclusion that Bayes factors are a wonderful solution to the error inflation
due to optional stopping in the frequentist framework, but this is not correct (de Heide &
Grünwald, 2017).
97
