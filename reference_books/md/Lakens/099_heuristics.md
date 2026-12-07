# Sample Size Justification > Heuristics

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 216-217. Cite as [Lakens/099_heuristics.md p.N].

<!-- p.216 -->
Chapter 8. Sample Size Justification
the 95% confidence interval would range from r = 0.197 to r = 0.397). This range is still
somewhat wide, but would probably increase our knowledge about the population value
above what stakeholders expected without any data. Explore which sample sizes are needed
to reduce the confidence interval width even further, to a range narrow enough that you
would find the estimate highly informative. Also explore which confidence intervals you
can expect when the true correlation is close to the lower and upper bound of the possible
range (i.e., -1 and 1, respectively).
An interactive version of this simulation is available in the online edition of this textbook.
8.8 Heuristics
When a researcher uses a heuristic, they are not able to justify their sample size themselves,
but they trust in a sample size recommended by some authority. When I started as a PhD
student in 2005 it was common to collect 15 participants in each between subject condition.
When asked why this was a common practice, no one was really sure, but people trusted that
there was a justification somewhere in the literature. Now, I realize there was no justification
for the heuristics we used. As Berkeley (1735) already observed: “Men learn the elements of
science from others: And every learner hath a deference more or less to authority, especially
the young learners, few of that kind caring to dwell long upon principles, but inclining
rather to take them upon trust: And things early admitted by repetition become familiar:
And this familiarity at length passeth for evidence.”
Some papers provide researchers with simple rules of thumb about the sample size that
should be collected. Such papers clearly fill a need, and are cited a lot, even when the advice
in these articles is flawed. For example, Wilson VanVoorhis & Morgan (2007) translate
an absolute minimum of 50+8 observations for regression analyses suggested by a rule of
thumb examined in S. B. Green (1991) into the recommendation to collect ~50 observations.
Green actually concludes in his article that “In summary, no specific minimum number
of subjects or minimum ratio of subjects-to-predictors was supported”. He does discuss
how a general rule of thumb of N = 50 + 8 provided an accurate minimum number of
observations for the ‘typical’ study in the social sciences because these have a ‘medium’ effect
size, as Green claims by citing Cohen (1988). Cohen actually didn’t claim that the typical
study in the social sciences has a ‘medium’ effect size, and instead said (1988, p. 13): “Many
effects sought in personality, social, and clinical-psychological research are likely to be small
effects as here defined”. We see how a string of mis-citations eventually leads to a misleading
rule of thumb.
Rules of thumb seem to primarily emerge due to mis-citations and/or overly simplistic
recommendations. Simonsohn, Nelson, and Simmons (2011) recommended that “Authors
must collect at least 20 observations per cell”. A later recommendation by the same authors
presented at a conference suggested to use n > 50, unless you study large effects (Simmons
et al., 2013). Regrettably, this advice is now often mis-cited as a justification to collect no
206

<!-- p.217 -->
8.9. No Justification
more than 50 observations per condition without considering the expected effect size. If
authors justify a specific sample size (e.g., n = 50) based on a general recommendation in
another paper, either they are mis-citing the paper, or the paper they are citing is flawed.
Another common heuristic is to collect the same number of observations as were collected in
a previous study. This strategy is not recommended in scientific disciplines with widespread
publication bias, and/or where novel and surprising findings from largely exploratory single
studies are published. Using the same sample size as a previous study is only a valid approach
if the sample size justification in the previous study also applies to the current study. Instead
of stating that you intend to collect the same sample size as an earlier study, repeat the sample
size justification, and update it in light of any new information (such as the effect size in the
earlier study, see Table 8.6).
Peerreviewersandeditorsshouldcarefullyscrutinizerulesofthumbsamplesizejustifications,
because they can make it seem like a study has high informational value for an inferential goal
even when the study will yield uninformative results. Whenever one encounters a sample size
justification based on a heuristic, ask yourself: ‘Why is this heuristic used?’ It is important
to know what the logic behind a heuristic is to determine whether the heuristic is valid for a
specific situation. In most cases, heuristics are based on weak logic, and not widely applicable.
That said, it might be possible that fields develop valid heuristics for sample size justifications.
For example, it is possible that a research area reaches widespread agreement that effects
smaller than d = 0.3 are too small to be of interest, and all studies in a field use sequential
designs (see below) that have 90% power to detect a d = 0.3. Alternatively, it is possible that
a field agrees that data should be collected with a desired level of accuracy, irrespective of the
true effect size. In these cases, valid heuristics would exist based on generally agreed goals
of data collection. For example, Simonsohn (2015) suggests to design replication studies
that have 2.5 times as large sample sizes as the original study, as this provides 80% power
for an equivalence test against an equivalence bound set to the effect the original study had
33% power to detect, assuming the true effect size is 0. As original authors typically do not
specify which effect size would falsify their hypothesis, the heuristic underlying this ‘small
telescopes’ approach is a good starting point for a replication study with the inferential goal
to reject the presence of an effect as large as was described in an earlier publication. It is
the responsibility of researchers to gain the knowledge to distinguish valid heuristics from
mindless heuristics, and to be able to evaluate whether a heuristic will yield an informative
result given the inferential goal of the researchers in a specific study, or not.
8.9 No Justification
It might sound like a contradictio in terminis, but it is useful to distinguish a final category
where researchers explicitly state they do not have a justification for their sample size. Perhaps
the resources were available to collect more data, but they were not used. A researcher could
have performed a power analysis, or planned for precision, but they did not. In those cases,
instead of pretending there was a justification for the sample size, honesty requires you to
207
