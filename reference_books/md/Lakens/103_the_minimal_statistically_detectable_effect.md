# Sample Size Justification > The Minimal Statistically Detectable Effect

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 219-221. Cite as [Lakens/103_the_minimal_statistically_detectable_effect.md p.N].

<!-- p.219 -->
8.12. The Minimal Statistically Detectable Effect
It can be challenging to determine the smallest effect size of interest whenever theories are
not very developed, or when the research question is far removed from practical applications,
but it is still worth thinking about which effects would be too small to matter. A first step
forward is to discuss which effect sizes are considered meaningful in a specific research line
with your peers. Researchers will differ in the effect sizes they consider large enough to be
worthwhile (Murphy et al., 2014). Just as not every scientist will find every research question
interesting enough to study, not every scientist will consider the same effect sizes interesting
enough to study, and different stakeholders will differ in which effect sizes are considered
meaningful (Kelley & Preacher, 2012).
Even though it might be challenging, there are important benefits of being able to specify
the smallest effect size of interest. The population effect size is always uncertain (indeed,
estimating this is typically one of the goals of the study), and therefore whenever a study
is powered for an expected effect size, there is considerable uncertainty about whether the
statistical power is high enough to detect the true effect in the population. However, if the
smallest effect size of interest can be specified and agreed upon after careful deliberation, it
becomes possible to design a study that has sufficient power (given the inferential goal to
detect or reject the smallest effect size of interest with a certain error rate). Put differently,
although the smallest effect of interest may be subjective (one researcher might find effect
sizes smaller than d = 0.3 meaningless, while another researcher might still be interested in
effects smaller than d = 0.1), and there might be uncertainty about the parameters required
to specify the smallest effect size of interest (e.g., when performing a cost-benefit analysis),
once researchers determine the smallest effect size of interest, a study can be designed with
a known Type II error rate to detect or reject this value. For this reason an a-priori power
based on a smallest effect size of interest is generally preferred, whenever researchers are
able to specify one (Aberson, 2019; Albers & Lakens, 2018; G. W. Brown, 1983; Cascio &
Zedeck, 1983; Dienes, 2014; Lenth, 2001).
8.12 The Minimal Statistically Detectable Effect
The minimal statistically detectable effect is the smallest effect size that, if observed, would
yield a statistically significant p-value (J. Cook et al., 2014). In Figure 8.4, the distribution of
Cohen’s d is plotted for 15 participants per group when the true effect size is either d = 0 or
d = 0.5. This figure is similar to Figure 8.2, with the addition that the critical d is indicated.
We see that with such a small number of observations in each group only observed effects
larger than d = 0.75 will be statistically significant. Whether such effect sizes are interesting,
and can realistically be expected, should be carefully considered and justified.
209

<!-- p.220 -->
Chapter 8. Sample Size Justification
−1
0
1
2
0.0
1.0
2.0
Cohen's d
Density
Critical d =  0.75
Figure 8.4: Critical effect size for an independent t test with n = 15 per group and 𝛼= 0.05.
Computing a minimal statistically detectable effect is useful for a study where no a-priori
power analysis is performed, both for studies in the published literature that do not report a
sample size justification (Lakens, Scheel, et al., 2018), as for researchers who rely on heuristics
for their sample size justification.
It can be informative to ask yourself whether the critical effect size for a study design is
within the range of effect sizes that can realistically be expected. If not, then whenever a
significant effect is observed in a published study, either the effect size is surprisingly larger
than expected, or more likely, it is an upwardly biased effect size estimate. In the latter case,
given publication bias, published studies will lead to biased effect size estimates. If it is still
possible to increase the sample size, for example by ignoring rules of thumb and instead
performing an a-priori power analysis, then do so. If it is not possible to increase the sample
size, for example due to resource constraints, then reflecting on the minimal statistically
detectable effect should make it clear that an analysis of the data should not focus on p
values, but on the effect size and the confidence interval (see Table 8.3).
It is also useful to compute the minimal statistically detectable effect if an ‘optimistic’ power
analysis is performed. For example, if you believe a best case scenario for the true effect size
is d = 0.57 and use this optimistic expectation in an a-priori power analysis, effects smaller
than d = 0.4 will not be statistically significant when you collect 50 observations in a two
independent group design. If your worst case scenario for the alternative hypothesis is a true
effect size of d = 0.35 your design would not allow you to declare a significant effect if effect
size estimates close to the worst case scenario are observed. Taking into account the minimal
210

<!-- p.221 -->
8.13. What is the Expected Effect Size?
statistically detectable effect size should make you reflect on whether a hypothesis test will
yield an informative answer, and whether your current approach to sample size justification
(e.g., the use of rules of thumb, or letting resource constraints determine the sample size)
leads to an informative study, or not.
8.13 What is the Expected Effect Size?
Although the true population effect size is always unknown, there are situations where
researchers have a reasonable expectation of the effect size in a study, and want to use this
expected effect size in an a-priori power analysis. Even if expectations for the observed effect
size are largely a guess, it is always useful to explicitly consider which effect sizes are expected.
A researcher can justify a sample size based on the effect size they expect, even if such a study
would not be very informative with respect to the smallest effect size of interest. In such
cases a study is informative for one inferential goal (testing whether the expected effect size
is present or absent), but not highly informative for the second goal (testing whether the
smallest effect size of interest is present or absent).
There are typically three sources for expectations about the population effect size: a meta-
analysis, a previous study, or a theoretical model. It is tempting for researchers to be overly
optimistic about the expected effect size in an a-priori power analysis, as higher effect size
estimates yield lower sample sizes, but being too optimistic increases the probability of
observing a false negative result. When reviewing a sample size justification based on an
a-priori power analysis, it is important to critically evaluate the justification for the expected
effect size used in power analyses.
8.14 Using an Estimate from a Meta-Analysis
In a perfect world effect size estimates from a meta-analysis would provide researchers with
the most accurate information about which effect size they could expect. Due to widespread
publication bias in science, effect size estimates from meta-analyses are regrettably not always
accurate. They can be biased, sometimes substantially so. Furthermore, meta-analyses
typically have considerable heterogeneity, which means that the meta-analytic effect size
estimate differs for subsets of studies that make up the meta-analysis. So, although it might
seem useful to use a meta-analytic effect size estimate of the effect you are studying in your
power analysis, you need to take great care before doing so.
If a researcher wants to enter a meta-analytic effect size estimate in an a-priori power analysis,
they need to consider three things (see Table 8.5). First, the studies included in the meta-
analysis should be similar enough to the study they are performing that it is reasonable to
expect a similar effect size. In essence, this requires evaluating the generalizability of the
effect size estimate to the new study. It is important to carefully consider differences between
211
