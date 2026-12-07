# Equivalence Testing and Interval Hypotheses > Setting the Smallest Effect Size of Interest to the Minimal Statistically Detectable Effect

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 280-282. Cite as [Lakens/134_setting_the_smallest_effect_size_of_interest_to.md p.N].

<!-- p.280 -->
Chapter 9. Equivalence Testing and Interval Hypotheses
2.5 times the original sample size no matter how big that original sample was. When samples
are very large, however, that may not be the question of interest.” Always think about the
question you want to ask, and design the study so that it provides an informative answer
for a question of interest. Do not automatically follow a 2.5 times n heuristic, and always
reflect on whether the use of a suggested procedure is appropriate in your situation.
9.12 Setting the Smallest Effect Size of Interest to the Minimal
Statistically Detectable Effect
Given a sample size and alpha level, every test has a minimal statistically detectable effect.
For example, given a test with 86 participants in each group, and an alpha level of 5%, only
t-tests which yield a t ≥1.974 will be statistically significant. In other words, t = 1.974 is the
critical t-value. Given a sample size and alpha level, the critical t-value can be transformed
into a critical d-value. As visualized in Figure 9.8, with n = 50 in each group and an alpha
level of 5% the critical d-value is 0.4. This means that only effects larger than 0.4 will yield a
p < 0.05. The critical d-value is influenced by the sample size per group, and the alpha level,
but does not depend on the the true effect size.
Figure 9.8: Null and alternative distribution with Type 1 and Type 2 error indicating the
smallest effect size that will be statistically significant with n = 50 per condition.
It is possible to observe a statistically significant test result if the true effect size is smaller
than the critical effect size. Due to random variation, it is possible to observe a larger value
in a sample than is the true value in the population. This is the reason the statistical power
of a test is never 0 in a null hypothesis significance test. As illustrated in Figure 9.9, even if
the true effect size is smaller than the critical value (i.e., if the true effect size is 0.2) we see
270

<!-- p.281 -->
9.12. Setting the Smallest Effect Size of Interest to the Minimal Statistically
Detectable Effect
from the distribution that we can expect some observed effect sizes to be larger than 0.4 when
the true population effect size is d = 0.2 – if we compute the statistical power for this test,
it turns out we can expect 16.77% of the observed effect sizes will be larger than 0.4, in the
long run. That is not a lot, but it is something. This is also the reason why publication bias
combined with underpowered research is problematic: It leads to a large overestimation
of the true effect size when only observed effect sizes from statistically significant findings
in underpowered studies end up in the scientific literature.
Figure 9.9: Null and alternative distribution with Type 1 and Type 2 error indicating the
smallest effect size that will be statistically significant with n = 50 per condition.
We can use the minimal statistically detectable effect to set the SESOI for replication studies.
If you attempt to replicate a study, one justifiable option when choosing the smallest effect
size of interest (SESOI) is to use the smallest observed effect size that could have been
statistically significant in the study you are replicating. In other words, you decide that
effects that could not have yielded a p-value less than 𝛼% in an original study will not be
considered meaningful in the replication study. The assumption here is that the original
authors were interested in observing a significant effect, and thus were not interested in
observed effect sizes that could not have yielded a significant result. It might be likely that the
original authors did not consider which effect sizes their study had good statistical power to
detect, or that they were interested in smaller effects but gambled on observing an especially
large effect in the sample purely as a result of random variation. Even then, when building
on earlier research that does not specify a SESOI, a justifiable starting point might be to set
the SESOI to the smallest effect size that, when observed in the original study, could have
been statistically significant. Not all researchers might agree with this (e.g., the original
authors might say they actually cared just as much about an effect of d =0.001). However,
as we try to change the field from the current situation where no one specifies what would
falsify their hypothesis, or what their smallest effect size of interest is, this approach is one
way to get started. In practice, as explained in the section on post-hoc power, due to the
271

<!-- p.282 -->
Chapter 9. Equivalence Testing and Interval Hypotheses
relation between p = 0.05 and 50% power for the observed effect size, this justification for a
SESOI will mean that the SESOI is set to the effect size the original study had 50% power to
detect for an independent ttest. This approach is in some ways similar to the small telescopes
approach by Simonsohn (2015), except that it will lead to a somewhat larger SESOI.
Setting a smallest effect size of interest for a replication study is a bit like a tennis match.
Original authors serve and hit the ball across the net, saying ‘look, something is going on’.
The approach to set the SESOI to the effect size that could have been significant in the
original study is a return volley which allows you to say ‘there does not seem to be anything
large enough that could have been significant in your own original study’ after performing
a well-designed replication study with high statistical power to reject the SESOI. This is
never the end of the match – the original authors can attempt to return the ball with a more
specific statement about effects their theory predicts, and demonstrate such a smaller effect
size is present. But the ball is back in their court, and if they want to continue to claim there
is an effect, they will have to support their claim by new data.
Beyond replication studies, the minimal statistically detectable effect can also be computed
based on the sample sizes that are typically used in a research field. For example, imagine
a line of research in which a hypothesis has almost always been tested by performing a
one-sample t-test, and where the sample sizes that are collected are always smaller than 100
observations. A one-sample t-test on 100 observations, using an alpha of .05 (two sided),
has 80% power to detect an effect of d = 0.28 (as can be calculated in a sensitivity power
analysis). In a new study, concluding that one can reliably reject the presence of effects more
extreme than d = 0.28 suggests that sample sizes of 100 might not be enough to detect effects
in such research lines. Rejecting the presence of effects more extreme than d = 0.28 does
not test a theoretical prediction, but it contributes to the literature by answering a resource
question. It suggests that future studies in this research line will need to change the design
of their studies by substantially increasing the sample size. Setting the smallest effect size
of interest based on this approach does not answer any theoretical question (after all, the
SESOI is not based on any theoretical prediction). But this approach to specifying a smallest
effect size of interest can make a useful contribution to the literature by informing peers
that the effect is not large enough so that it can be reliably studied given the sample sizes
researchers are typically collecting. It does not mean that the effect is not interesting, but it
might be an indication that the field will need to coordinate data collection in the future,
because the effect is too small to reliable study with the sample sizes that have been collected
in the past.
9.13 Test Yourself
272
