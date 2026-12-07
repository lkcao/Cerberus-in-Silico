# Sample Size Justification > Using an Estimate from a Meta-Analysis

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 221-222. Cite as [Lakens/105_using_an_estimate_from_a_meta_analysis.md p.N].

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

<!-- p.222 -->
Chapter 8. Sample Size Justification
the meta-analyzed studies and the planned study, with respect to the manipulation, the
measure, the population, and any other relevant variables.
Second, researchers should check whether the effect sizes reported in the meta-analysis
are homogeneous. If there is substantial heterogeinity in the meta-analytic effect sizes, it
means not all included studies can be expected to have the same true effect size estimate.
A meta-analytic estimate should be used based on the subset of studies that most closely
represent the planned study. Note that heterogeneity remains a possibility (even direct
replication studies can show heterogeneity when unmeasured variables moderate the effect
size in each sample (Kenny & Judd, 2019; Olsson-Collentine et al., 2020)), so the main
goal of selecting similar studies is to use existing data to increase the probability that your
expectation is accurate, without guaranteeing it will be.
Third, the meta-analytic effect size estimate should not be biased. Check if the bias detection
tests that are reported in the meta-analysis are state-of-the-art, or perform multiple bias
detection tests yourself (Carter et al., 2019), and consider bias corrected effect size estimates
(even though these estimates might still be biased, and do not necessarily reflect the true
population effect size).
Table 8.5: Overview of recommendations when justifying the use of a meta-analytic effect
size estimate for a power analysis.
What to take into account
How to take it into account?
Are the studies in the meta-analysis similar?
Are the studies in the meta-analyses very
similar in design, measures, and the
population to the study you are planning?
Evaluate the generalizability of the effect size
estimate to your study.
Are the studies in the meta-analysis
homogeneous?
Is there heterogeneity in the meta-analysis?
If so, use the meta-analytic effect size
estimate of the most relevant homogenous
subsample.
Is the effect size estimate unbiased?
Did the original study report bias detection
tests, and was there bias? If so, it might be
wise to use a more conservative effect size
estimate, based on bias correction
techniques while acknowledging these
corrected effect size estimates might not
represent the true meta-analytic effect size
estimate.
212
