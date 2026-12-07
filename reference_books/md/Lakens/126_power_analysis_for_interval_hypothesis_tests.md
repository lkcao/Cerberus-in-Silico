# Equivalence Testing and Interval Hypotheses > Power Analysis for Interval Hypothesis Tests

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 266-268. Cite as [Lakens/126_power_analysis_for_interval_hypothesis_tests.md p.N].

<!-- p.266 -->
Chapter 9. Equivalence Testing and Interval Hypotheses
nor the equivalence test can be correctly rejected (and any significant test would be a Type 1
error). If a researcher can collect sufficient data (so that the test has high statistical power),
and is relatively confident that the true effect size will be larger or smaller than the smallest
effect of interest, then the combination of a minimum effect test and an equivalence test can
be attractive as such a hypothesis test is likely to yield an informative answer to the research
question.
9.4 Power Analysis for Interval Hypothesis Tests
When designing a study it is a sensible strategy to always plan for both the presence and
the absence of an effect. Several scientific journals require a sample size justification for
Registered Reports where the statistical power to reject the null hypothesis is high, but
where the study is also capable of demonstrating the absence of an effect, for example by
also performing a power analysis for an equivalence test. As we saw in the chapter on error
control and likelihoods null results are to be expected, and if you only think about the
possibility of observing a null effect when the data has been collected, it is often too late.
The statistical power for interval hypotheses depend on the alpha level, the sample size,
the smallest effect of interest you decide to test against, and the true effect size. For an
equivalence test, it is common to perform a power analysis assuming the true effect size is 0,
but this might not always be realistic. The closer the expected effect size is to the smallest
effect size of interest, the larger the sample size needed to reach a desired power. Don’t
be tempted to assume a true effect size of 0, if you have good reason to expect a small but
non-zero true effect size. The sample size that the power analysis indicates you need to
collect might be smaller, but in reality you also have a higher probability of an inconclusive
result. Earlier versions of TOSTER only enabled researchers to perform power analyses
for equivalence tests assuming a true effect size of 0, but a new power function by Aaron
Caldwell allows users to specify delta, the expected effect size.
Assume a researchers desired to achieve 90% power for an equivalence test with an equiva-
lence range from -0.5 to 0.5, with an alpha level of 0.05, and assuming a population effect
size of 0. A power analysis for an equivalence test can be performed to examine the required
sample size.
TOSTER::power_t_TOST(power = 0.9, delta = 0,
alpha = 0.05, type = "two.sample",
low_eqbound = -0.5, high_eqbound = 0.5)
Two-sample TOST power calculation
power = 0.9
beta = 0.1
256

<!-- p.267 -->
9.4. Power Analysis for Interval Hypothesis Tests
alpha = 0.05
n = 87.26261
delta = 0
sd = 1
bounds = -0.5, 0.5
NOTE: n is number in *each* group
We see that the required sample size is 88 participants in each condition for the independent
t-test. Let’s compare this power analysis to a situation where the researcher expects a true
effect of d = 0.1, instead of a true effect of 0. To be able to reliably reject effects larger than
0.5, we will need a larger sample size, just as how we need a larger sample size for a null
hypothesis test powered to detect d = 0.4 than a null hypothesis test powered to detect d =
0.5.
TOSTER::power_t_TOST(power = 0.9, delta = 0.1,
alpha = 0.05, type = "two.sample",
low_eqbound = -0.5, high_eqbound = 0.5)
Two-sample TOST power calculation
power = 0.9
beta = 0.1
alpha = 0.05
n = 108.9187
delta = 0.1
sd = 1
bounds = -0.5, 0.5
NOTE: n is number in *each* group
Weseethesamplesizehasnowincreasedto109participantsineachcondition. Asmentioned
before, it is not necessary to perform a two-sided equivalence test. It is also possible to
perform a one-sided equivalence test. An example of a situation where such a directional
test is appropriate is a replication study. If a previous study observed an effect of d = 0.48,
and you perform a replication study, you might decide to consider any effect smaller than d
= 0.2 a failure to replicate - including any effect in the opposite direction, such as an effect
of d = -0.3. Although most software for equivalence tests requires you to specify an upper
and lower bound for an equivalence range, you can mimic a one-sided test by setting the
equivalence bound in the direction you want to ignore to a low value so that the one-sided
test against this value will always be statistically significant. This can also be used to perform
a power analysis for a minimum effect test, where one bound is the minimum effect of
interest, and the other bound is set to an extreme value on the other side of the expected
effect size.
257

<!-- p.268 -->
Chapter 9. Equivalence Testing and Interval Hypotheses
In the power analysis for an equivalence test example below, the lower bound is set to -5 (it
should be set low enough such that lowering it even further has no noticeable effect). We see
that the new power function in the TOSTER package takes the directional prediction into
account, and just as with directional predictions in a nil null hypothesis test, a directional
prediction in an equivalence test is more efficient, and only 70 observations are needed to
achieve 90% power.
# New TOSTER power functions allows power for expected non-zero effect.
TOSTER::power_t_TOST(power = 0.9, delta = 0,
alpha = 0.05, type = "two.sample",
low_eqbound = -5, high_eqbound = 0.5)
Two-sample TOST power calculation
power = 0.9
beta = 0.1
alpha = 0.05
n = 69.19784
delta = 0
sd = 1
bounds = -5.0, 0.5
NOTE: n is number in *each* group
Statistical software offers options for power analyses for some statistical tests, but not for all
tests. Just as with power analysis for a nil null hypothesis test, it can be necessary to use a
simulation-based approach to power analysis. In the interactive calculator below you can
perform a priori power analyses for an independent t-test. Explore the effects on the required
sample size of a wider or more narrow bound, tests again a null effect (a true difference of
0) or a non nill null (e.g., a small true difference) and a higher or lower desired statistical
power.
An interactive power analysis calculator for an equivalence test for an independent t-test is
available in the online version of this book.
9.5 The Bayesian ROPE procedure
In Bayesian estimation, one way to argue for the absence of a meaningful effect is the
region of practical equivalence (ROPE) procedure (Kruschke, 2013), which is “somewhat
analogous to frequentist equivalence testing” (Kruschke & Liddell, 2017). In the ROPE
procedure, an equivalence range is specified, just as in equivalence testing, but the Bayesian
highest density interval based on a posterior distribution (as explained in the chapter on
Bayesian statistics) is used instead of the confidence interval.
258
