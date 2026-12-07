# Sample Size Justification > Planning for Precision

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 214-216. Cite as [Lakens/098_planning_for_precision.md p.N].

<!-- p.214 -->
Chapter 8. Sample Size Justification
What to take into account?
How to take it into account?
For each power analysis, specify the effect
size metric, the effect size, and the
justification for powering for this effect size.
Report the effect size metric (e.g., Cohen’s
d, Cohen’s f), the effect size (e.g., 0.3). and
the justification for the effect size, and
whether it is based is based on a smallest
effect size of interest, a meta-analytic effect
size estimate, the estimate of a single
previous study, or some other source.
Consider the possibility that the null
hypothesis is true.
Perform a power analysis for the test that is
planned to examine the absence of a
meaningful effect (e.g., power for an
equivalence test).
Make sure the power analysis is
reproducible.
Include the code used to run the power
analysis, or print a report containing the
details about the power analyses that has
been performed.
8.7 Planning for Precision
Some researchers have suggested to justify sample sizes based on a desired level of precision
of the estimate (Cumming & Calin-Jageman, 2016; Kruschke, 2018; Maxwell et al., 2008).
The goal when justifying a sample size based on precision is to collect data to achieve a
desired width of the confidence interval around a parameter estimate. The width of the
confidence interval around the parameter estimate depends on the standard deviation and
the number of observations. The only aspect a researcher needs to justify for a sample size
justification based on accuracy is the desired width of the confidence interval with respect
to their inferential goal, and their assumption about the population standard deviation of
the measure.
If a researcher has determined the desired accuracy, and has a good estimate of the true
standard deviation of the measure, it is straightforward to calculate the sample size needed
for a desired level of accuracy. For example, when measuring the IQ of a group of individuals
a researcher might desire to estimate the IQ score within an error range of 2 IQ points for
95% of the observed means, in the long run. The required sample size to achieve this desired
level of accuracy (assuming normally distributed data) can be computed by:
𝑁= (𝑧⋅𝑠𝑑
𝑒𝑟𝑟𝑜𝑟)
2
where N is the number of observations, z is the critical value related to the desired confidence
interval, sd is the standard deviation of IQ scores in the population, and error is the width of
204

<!-- p.215 -->
8.7. Planning for Precision
the confidence interval within which the mean should fall, with the desired error rate. In this
example, (1.96 × 15 / 2)^2 = 216.1 observations. If a researcher desires 95% of the means to
fall within a 2 IQ point range around the true population mean, 217 observations should be
collected. If a desired accuracy for a non-zero mean difference is computed, accuracy is based
on a non-central t-distribution. For these calculations, an expected effect size estimate needs
to be provided, but it has relatively little influence on the required sample size (Maxwell et
al., 2008). It is also possible to incorporate uncertainty about the observed effect size in the
sample size calculation, known as assurance (Kelley & Rausch, 2006). The MBESS package
in R provides functions to compute sample sizes for a wide range of tests (Kelley, 2007).
What is less straightforward is to justify how a desired level of accuracy is related to inferential
goals. There is no literature that helps researchers to choose a desired width of the confidence
interval. Morey (2020) convincingly argues that most practical use-cases of planning for
precision involve an inferential goal of distinguishing an observed effect from other effect
sizes (for a Bayesian perspective, see Kruschke (2018)). For example, a researcher might
expect an effect size of r = 0.4 and would treat observed correlations that differ more than
0.2 (i.e., 0.2 < r < 0.6) differently, in that effects of r = 0.6 or larger are considered too large to
be caused by the assumed underlying mechanism (Hilgard, 2021), while effects smaller than
r = 0.2 are considered too small to support the theoretical prediction. If the goal is indeed to
get an effect size estimate that is precise enough so that two effects can be differentiated with
high probability, the inferential goal is actually a hypothesis test, which requires designing a
study with sufficient power to reject effects (e.g., testing a range prediction of correlations
between 0.2 and 0.6).
If researchers do not want to test a hypothesis, for example because they prefer an estimation
approach over a testing approach, then in the absence of clear guidelines that help researchers
to justify a desired level of precision, one solution might be to rely on a generally accepted
norm of precision. This norm could be based on ideas about a certain resolution below
which measurements in a research area no longer lead to noticeably different inferences. Just
as researchers normatively use an alpha level of 0.05, they could plan studies to achieve a
desired confidence interval width around the observed effect that is determined by a norm.
Future work is needed to help researchers choose a confidence interval width when planning
for accuracy (see also the section on which confidence interval to use in Bayesian tests of
range predictions).
In the interactive visualization below, you can explore the required sample size to precisely
estimate a correlation. First, take a moment to think about which level of accuracy you
think is sufficient if you would estimate a correlation. If the true correlation is 0.3, how wide
would you prefer the confidence interval to be? If data is collected from 50 observations, the
confidence interval would range from r = 0.024 to r = 0.534. Would the informational value
provided by this sample size be high enough to warrant data collection? If all stakeholders
would already strongly believe that the true correlation falls within this range, collecting the
data would not tell the stakeholders anything they didn’t already know. Which confidence
interval width would increase our knowledge about the correlation? Change the setting to
Accuracy -> N, and set a desired confidence interval width (for example, 0.2, which means
205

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
