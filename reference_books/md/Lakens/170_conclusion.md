# Bias detection > Conclusion

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 390-390. Cite as [Lakens/170_conclusion.md p.N].

<!-- p.390 -->
Chapter 12. Bias detection
statistically from the observed discovery rate, as indicated by the fact that the confidence
interval of the EDR does not overlap with the ODR of 0.96. This means there is clear
indication of selection bias based on the z-curve analysis. The expected replicability rate for
these studies is only 0.052, which is in line with the expectation that we will only observe
5% Type 1 errors, as there was no true effect in this simulation. Thus, even though we only
entered significant p-values, z-curve analysis correctly suggests that we should not expect
these results to replicate at a higher frequency than the Type 1 error rate.
12.6 Conclusion
Publication bias is a big problem in science. It is present in almost all meta-analyses per-
formed on the primary hypothesis test in scientific articles, because these articles are much
more likely to be submitted and accepted for publication if the primary hypothesis test is
statistically significant. Meta-analytic effect size estimates that are not adjusted for bias will
almost always overestimate the true effect size, and bias-adjusted effect sizes might still be
misleading. Having messed up the scientific literature through publication bias, there is no
way for us to know whether we are computing accurate meta-analytic effect sizes estimates
from the literature. Publication bias inflates the effect size estimate to an unknown extent,
and there have already have been several cases where the true effect size turned out to be zero.
The publication bias tests in this chapter might not provide certainty about the unbiased
effect size, but they can function as a red flag to indicate when bias is present, and provide
adjusted estimates that, if the underlying model of publication bias is correct, might well be
closer to the truth.
There is a lot of activity in the literature on tests for publication bias. There are many
different tests, and you need to carefully check the assumptions of each test before applying
it. Most tests don’t work well when there is large heterogeneity, and heterogeneity is quite
likely. A meta-analysis should always examine whether there is publication bias, preferably
using multiple publication bias tests, and therefore it is useful to not just code effect sizes,
but also code test statistics or p-values. None of the bias detection techniques discussed
in this chapter will be a silver bullet, but they will be better than naively interpreting the
uncorrected effect size estimate from the meta-analysis.
Foranotheropeneducationalresourceontestsforpublicationbias, seeDoingMeta-Analysis
in R.
12.7 Test Yourself
Q1: What happens when there is publication bias because researchers only publish statisti-
cally significant results (p < 𝛼), and you calculate the effect size in a meta-analysis?
380
